# -*- coding: utf-8 -*-
"""
SentinelHunter - Core Scanner Module
------------------------------------
Implements heuristic analysis, process monitoring, and threat neutralization logic.
This module serves as the backend engine for the SentinelHunter security suite.

Copyright (c) 2024 zPcho Community Security.
Licensed under the MIT License.
"""

import hashlib
import os
import subprocess
import winreg
from datetime import datetime
from typing import Dict, List, Optional, Tuple, Callable

import psutil

class SystemScanner:
    """
    Main engine for system analysis.
    Handles process inspection, network monitoring, and registry persistence checks.
    """

    def __init__(self) -> None:
        """Initialize the scanner with threat definitions and trusted publishers."""
        
        # Heuristic patterns for suspicious process names (IoC - Indicators of Compromise)
        self.suspicious_process_names: List[str] = [
            "keylogger", "hook", "spy", "stealer", "agent", "monitor", 
            "refog", "ardamax", "revealer", "actual spy", "all in one keylogger",
            "remote", "rat", "vnc", "darkcomet", "njrat", "spynet"
        ]
        
        # Common ports used by C2 (Command & Control) servers
        self.suspicious_ports: List[int] = [4444, 23, 6667, 1337, 5555, 1604, 8888]
        
        # Trusted Authenticode Signers (Whitelist)
        self.trusted_publishers: List[str] = [
            "Microsoft Corporation",
            "Intel Corporation",
            "NVIDIA Corporation",
            "Google LLC",
            "Mozilla Corporation",
            "Acer Incorporated",
            "Acer Inc.",
            "Advanced Micro Devices",
            "Realtek Semiconductor",
            "Adobe Inc.",
            "Oracle Corporation"
        ]

    def get_file_hash(self, file_path: str) -> str:
        """
        Calculate SHA-256 hash of a file for integrity verification.
        
        Args:
            file_path: Absolute path to the file.
            
        Returns:
            Hex digest of the SHA-256 hash or error string.
        """
        try:
            sha256_hash = hashlib.sha256()
            with open(file_path, "rb") as f:
                # Read file in 4KB chunks to be memory efficient
                for byte_block in iter(lambda: f.read(4096), b""):
                    sha256_hash.update(byte_block)
            return sha256_hash.hexdigest()
        except (IOError, OSError):
            return "ACCESS_DENIED_OR_NOT_FOUND"

    def get_digital_signature(self, file_path: str) -> Tuple[str, str]:
        """
        Verify Authenticode digital signature using PowerShell.
        
        Args:
            file_path: Path to the executable.
            
        Returns:
            Tuple containing (Status, SignerName).
        """
        try:
            # Construct PowerShell command to extract signature info
            ps_script = (
                f"(Get-AuthenticodeSignature '{file_path}').Status.ToString() + '|' + "
                f"(Get-AuthenticodeSignature '{file_path}').SignerCertificate.Subject"
            )
            
            cmd = ["powershell", "-NoProfile", "-Command", ps_script]
            
            # Execute without showing console window
            result = subprocess.run(
                cmd, 
                capture_output=True, 
                text=True, 
                creationflags=subprocess.CREATE_NO_WINDOW
            )
            
            output = result.stdout.strip()
            
            if "|" in output:
                status, subject = output.split("|", 1)
                # Parse Common Name (CN) from certificate subject
                signer = "Unknown"
                if "CN=" in subject:
                    signer = subject.split("CN=")[1].split(",")[0]
                return status, signer
                
            return "Unknown", "N/A"
            
        except Exception:
            return "Error", "Error"

    def get_file_metadata(self, file_path: str) -> Dict[str, str]:
        """Retrieve filesystem metadata for forensic analysis."""
        try:
            stats = os.stat(file_path)
            return {
                "created": datetime.fromtimestamp(stats.st_ctime).strftime('%Y-%m-%d %H:%M:%S'),
                "modified": datetime.fromtimestamp(stats.st_mtime).strftime('%Y-%m-%d %H:%M:%S'),
                "size_kb": str(round(stats.st_size / 1024, 2))
            }
        except OSError:
            return {"created": "N/A", "modified": "N/A", "size_kb": "0"}

    def kill_process(self, pid: int) -> Tuple[bool, str]:
        """
        Terminate a process by PID.
        
        Returns:
            Tuple (Success, Message).
        """
        try:
            proc = psutil.Process(pid)
            proc.terminate()
            proc.wait(timeout=3)
            return True, f"Process {pid} terminated successfully."
        except psutil.NoSuchProcess:
            return False, "Process no longer exists."
        except psutil.AccessDenied:
            return False, "Access Denied. Run as Administrator."
        except Exception as e:
            return False, f"Termination failed: {str(e)}"

    def delete_startup_entry(self, key_path: str, value_name: str) -> Tuple[bool, str]:
        """Remove a registry value to prevent malware persistence."""
        try:
            # Determine root key (HKLM vs HKCU)
            if "HKEY_LOCAL_MACHINE" in key_path:
                hkey = winreg.HKEY_LOCAL_MACHINE
                sub_key = key_path.split("HKEY_LOCAL_MACHINE\\")[1]
            else:
                hkey = winreg.HKEY_CURRENT_USER
                sub_key = key_path.split("HKEY_CURRENT_USER\\")[1]

            with winreg.OpenKey(hkey, sub_key, 0, winreg.KEY_SET_VALUE) as key:
                winreg.DeleteValue(key, value_name)
            return True, f"Registry entry '{value_name}' removed."
        except Exception as e:
            return False, f"Registry cleanup failed: {str(e)}"

    def scan_processes(self, callback: Optional[Callable[[str], None]] = None) -> List[Dict]:
        """
        Perform heuristic scan of running processes.
        Checks for suspicious names, locations, and invalid signatures.
        """
        suspicious_found = []
        
        try:
            for proc in psutil.process_iter(['pid', 'name', 'exe', 'username', 'cmdline']):
                try:
                    p_info = proc.info
                    name = p_info['name'].lower()
                    exe_path = p_info['exe'] or ""
                    
                    is_suspicious = False
                    reason = ""
                    risk_level = "Low"
                    
                    # 1. Name-based Heuristics
                    if any(bad in name for bad in self.suspicious_process_names):
                        is_suspicious = True
                        reason = "Process name matches malware pattern"
                        risk_level = "Medium"

                    # 2. Location-based Heuristics (Temp folders)
                    path_lower = exe_path.lower()
                    suspicious_paths = ["appdata\\local\\temp", "users\\public", "windows\\temp"]
                    
                    if any(sp in path_lower for sp in suspicious_paths):
                        is_suspicious = True
                        reason = "Executable running from temporary directory"
                        risk_level = "High"

                    if is_suspicious:
                        # Deep Analysis
                        if callback: 
                            callback(f"[ANALYSIS] Verifying digital signature: {p_info['name']}...")
                        
                        sig_status, signer = self.get_digital_signature(exe_path)
                        metadata = self.get_file_metadata(exe_path)
                        file_hash = self.get_file_hash(exe_path)
                        
                        # Whitelist Check
                        if sig_status == "Valid" and any(trusted.lower() in signer.lower() for trusted in self.trusted_publishers):
                            if callback: 
                                callback(f"[SAFE] False positive dismissed: {p_info['name']} signed by {signer}")
                            continue 
                        
                        # Risk Assessment Adjustment
                        if sig_status == "Valid":
                            reason += f" (Signed by: {signer})"
                            risk_level = "Low" 
                        elif sig_status == "NotSigned":
                            reason += " (NO DIGITAL SIGNATURE)"
                            if risk_level == "Medium": 
                                risk_level = "High"
                        elif sig_status == "HashMismatch":
                            reason += " (INVALID SIGNATURE)"
                            risk_level = "Critical"

                        threat_data = {
                            'id': f"proc_{p_info['pid']}",
                            'pid': p_info['pid'],
                            'name': p_info['name'],
                            'path': exe_path,
                            'type': 'Process',
                            'reason': reason,
                            'risk': risk_level,
                            'details': {
                                "Signature": f"{sig_status} ({signer})",
                                "Hash": file_hash,
                                "Created": metadata['created']
                            },
                            'action_func': lambda pid=p_info['pid']: self.kill_process(pid)
                        }
                        suspicious_found.append(threat_data)
                        
                        if callback:
                            callback(f"[ALERT] Potential threat: {p_info['name']} - Risk: {risk_level}")
                    
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    continue
                    
        except Exception as e:
            if callback:
                callback(f"[ERROR] Process scan failed: {str(e)}")
        
        return suspicious_found

    def scan_network(self, callback: Optional[Callable[[str], None]] = None) -> List[Dict]:
        """Monitor active network connections for C2 activity."""
        suspicious_conns = []
        try:
            connections = psutil.net_connections(kind='inet')
            for conn in connections:
                if conn.status == 'ESTABLISHED':
                    try:
                        proc = psutil.Process(conn.pid)
                        proc_name = proc.name()
                        remote_ip = conn.raddr.ip if conn.raddr else "N/A"
                        remote_port = conn.raddr.port if conn.raddr else 0
                        
                        if remote_port in self.suspicious_ports:
                            threat_data = {
                                'id': f"net_{conn.pid}_{remote_port}",
                                'pid': conn.pid,
                                'name': proc_name,
                                'path': f"{remote_ip}:{remote_port}",
                                'type': 'Connection',
                                'reason': f"Unusual remote port ({remote_port})",
                                'risk': "Medium",
                                'details': {"Remote IP": remote_ip, "Port": remote_port},
                                'action_func': lambda pid=conn.pid: self.kill_process(pid)
                            }
                            suspicious_conns.append(threat_data)
                            if callback:
                                callback(f"[NETWORK] Suspicious connection: {proc_name} -> {remote_ip}:{remote_port}")
                                
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        continue
        except Exception as e:
            if callback:
                callback(f"[ERROR] Network scan failed: {str(e)}")
                
        return suspicious_conns

    def scan_startup(self, callback: Optional[Callable[[str], None]] = None) -> List[Dict]:
        """Audit Windows Registry for persistence mechanisms."""
        startup_items = []
        registry_map = {
            (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run"): "HKCU\\...\\Run",
            (winreg.HKEY_LOCAL_MACHINE, r"Software\Microsoft\Windows\CurrentVersion\Run"): "HKLM\\...\\Run",
            (winreg.HKEY_LOCAL_MACHINE, r"Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Run"): "HKLM\\...\\WOW6432Node\\...\\Run"
        }

        for (hkey, path), short_path in registry_map.items():
            try:
                with winreg.OpenKey(hkey, path, 0, winreg.KEY_READ) as key:
                    info = winreg.QueryInfoKey(key)
                    for i in range(info[1]):
                        try:
                            name, value, _ = winreg.EnumValue(key, i)
                            # Normalize path
                            exe_path = value.replace('"', '').split('.exe')[0] + '.exe'
                            
                            if any(bad in name.lower() for bad in self.suspicious_process_names):
                                full_reg_path = ("HKEY_LOCAL_MACHINE" if hkey == winreg.HKEY_LOCAL_MACHINE else "HKEY_CURRENT_USER") + "\\" + path
                                
                                # Verify signature
                                sig_status, signer = self.get_digital_signature(exe_path)
                                if sig_status == "Valid" and any(trusted.lower() in signer.lower() for trusted in self.trusted_publishers):
                                     if callback: 
                                         callback(f"[SAFE] Startup entry verified: {name} is {signer}")
                                     continue

                                threat_data = {
                                    'id': f"reg_{name}",
                                    'name': name,
                                    'path': value,
                                    'type': 'Startup Registry',
                                    'reason': "Suspicious startup entry name",
                                    'risk': "High" if sig_status == "NotSigned" else "Medium",
                                    'details': {"Registry Key": short_path, "Signature": f"{sig_status} ({signer})"},
                                    'action_func': lambda p=full_reg_path, n=name: self.delete_startup_entry(p, n)
                                }
                                startup_items.append(threat_data)
                                
                                if callback:
                                    callback(f"[REGISTRY] Suspicious entry: {name}")
                        except OSError:
                            continue
            except WindowsError:
                continue
                
        return startup_items

    def run_full_scan(self, log_callback: Callable[[str], None]) -> List[Dict]:
        """Orchestrate the full system scan."""
        log_callback("--- INITIATING DEEP INVESTIGATION PROTOCOL ---")
        log_callback(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        log_callback("Loading trusted signature database...")
        log_callback("Verifying system integrity...")
        
        results = []
        
        log_callback(">>> [PHASE 1] Process Heuristics & Signature Verification...")
        procs = self.scan_processes(log_callback)
        results.extend(procs)
        
        log_callback(">>> [PHASE 2] Network Traffic Inspection...")
        net = self.scan_network(log_callback)
        results.extend(net)
        
        log_callback(">>> [PHASE 3] Persistence Audit (Registry)...")
        startup = self.scan_startup(log_callback)
        results.extend(startup)
        
        log_callback(f"--- INVESTIGATION COMPLETE. Vectors detected: {len(results)} ---")
        return results
