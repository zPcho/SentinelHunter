# -*- coding: utf-8 -*-
"""
SentinelHunter - GUI & Main Entry Point
---------------------------------------
Modern graphical user interface for the security suite using CustomTkinter.
Handles user interaction, visualization of threats, and action dispatching.

Copyright (c) 2024 zPcho Community Security.
Licensed under the MIT License.
"""

import threading
import tkinter as tk
from tkinter import messagebox
from typing import Dict, Any, List

import customtkinter as ctk

from scanner import SystemScanner
from utils import is_admin

# Theme Configuration
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

# UI Constants (Cyber-Ops Palette)
COLOR_BG = "#1a1a1a"
COLOR_SIDEBAR = "#2d2d2d"
COLOR_ACCENT = "#00e5ff"  # Neon Cyan
COLOR_DANGER = "#ff3b30"  # Alert Red
COLOR_WARNING_ORANGE = "#e67e22"
COLOR_WARNING_YELLOW = "#f1c40f"
COLOR_SUCCESS = "#00ff7f" # Spring Green
COLOR_TEXT = "#ffffff"
COLOR_TEXT_DIM = "#a0a0a0"


class ResultCard(ctk.CTkFrame):
    """
    Interactive widget to display individual threat details.
    Allows the user to take action (neutralize) on specific items.
    """
    
    def __init__(self, master: Any, threat_data: Dict[str, Any], on_action: Any) -> None:
        """
        Initialize the result card.

        Args:
            master: Parent widget.
            threat_data: Dictionary containing threat details (id, name, risk, etc.).
            on_action: Callback function to execute when action button is clicked.
        """
        # Determine border color based on risk level
        risk = threat_data.get('risk', 'Unknown')
        border_col = COLOR_DANGER
        if risk == "Medium": 
            border_col = COLOR_WARNING_ORANGE
        elif risk == "Low": 
            border_col = COLOR_WARNING_YELLOW
        
        super().__init__(master, fg_color="#333333", corner_radius=10, border_width=1, border_color=border_col)
        self.threat_data = threat_data
        self.on_action = on_action
        
        # Header: Type and Risk Level
        header_text = f"[{threat_data['type'].upper()}] - RISK: {risk.upper()}"
        type_label = ctk.CTkLabel(
            self, 
            text=header_text, 
            text_color=border_col, 
            font=("Consolas", 12, "bold")
        )
        type_label.grid(row=0, column=0, columnspan=2, padx=10, pady=(10, 5), sticky="w")
        
        # Process/Item Name
        name_label = ctk.CTkLabel(
            self, 
            text=threat_data['name'], 
            font=("Segoe UI", 16, "bold"), 
            text_color="white"
        )
        name_label.grid(row=1, column=0, columnspan=2, padx=10, pady=0, sticky="w")
        
        # Detection Reason
        reason_label = ctk.CTkLabel(
            self, 
            text=f"DETECTION: {threat_data['reason']}", 
            font=("Segoe UI", 12, "bold"), 
            text_color="gray90"
        )
        reason_label.grid(row=2, column=0, columnspan=2, padx=10, pady=(5,0), sticky="w")

        # Technical Details
        details_text = f"Location: {threat_data['path']}\n"
        if 'details' in threat_data:
             det = threat_data['details']
             if 'Signature' in det: details_text += f"Digital Signature: {det['Signature']}\n"
             if 'Hash' in det: details_text += f"SHA-256: {det['Hash'][:15]}...\n"
             if 'Created' in det: details_text += f"Created: {det['Created']}"
        
        path_label = ctk.CTkLabel(
            self, 
            text=details_text, 
            font=("Consolas", 10), 
            text_color="gray70", 
            justify="left"
        )
        path_label.grid(row=3, column=0, padx=10, pady=10, sticky="w")

        # Action Button styling based on risk
        btn_color = COLOR_DANGER
        btn_hover = "#c0392b"
        if risk == "Low":
            btn_color = "#f39c12"
            btn_hover = "#d35400"

        action_btn = ctk.CTkButton(
            self, 
            text="NEUTRALIZE THREAT", 
            width=150, 
            height=30,
            fg_color=btn_color, 
            hover_color=btn_hover,
            font=("Segoe UI", 11, "bold"),
            command=self.execute_action
        )
        action_btn.grid(row=0, column=2, rowspan=4, padx=20, pady=20, sticky="e")
        
        self.grid_columnconfigure(0, weight=1)

    def execute_action(self) -> None:
        self.on_action(self.threat_data, self)


class SentinelHunterApp(ctk.CTk):
    """Main Application Window."""
    
    def __init__(self) -> None:
        super().__init__()

        # Window Setup
        self.title("SentinelHunter - Community Security Tool")
        self.geometry("1000x700")
        self.minsize(900, 600)
        
        # Initialize Logic
        self.scanner = SystemScanner()
        self.results_widgets: List[ResultCard] = []

        # Grid Layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._init_sidebar()
        self._init_content_area()
        
        # Show default view
        self.show_scan_view()

    def _init_sidebar(self) -> None:
        """Initialize the left navigation sidebar."""
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color=COLOR_SIDEBAR)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(5, weight=1)

        # Branding
        self.logo = ctk.CTkLabel(
            self.sidebar, 
            text="SENTINEL\nHUNTER", 
            font=("Orbitron", 22, "bold"), 
            text_color=COLOR_ACCENT
        )
        self.logo.grid(row=0, column=0, padx=20, pady=(30, 5))
        
        self.sub_logo = ctk.CTkLabel(
            self.sidebar, 
            text="COMMUNITY EDITION", 
            font=("Segoe UI", 10, "bold"), 
            text_color="gray"
        )
        self.sub_logo.grid(row=1, column=0, padx=20, pady=(0, 30))

        # Navigation Buttons
        self._create_nav_btn("SCAN DASHBOARD", self.show_scan_view, 2)
        self._create_nav_btn("THREAT REPORT", self.show_results_view, 3)
        self._create_nav_btn("ABOUT", self.show_about_view, 4)

        # Footer
        self.footer = ctk.CTkLabel(
            self.sidebar, 
            text="Developed by\nzPcho", 
            font=("Segoe UI", 11, "bold"), 
            text_color="gray50"
        )
        self.footer.grid(row=6, column=0, padx=20, pady=20)

    def _create_nav_btn(self, text: str, command: Any, row: int) -> None:
        btn = ctk.CTkButton(
            self.sidebar, 
            text=text, 
            command=command, 
            fg_color="transparent", 
            hover_color="#404040", 
            anchor="w", 
            font=("Segoe UI", 13, "bold"), 
            height=40
        )
        btn.grid(row=row, column=0, padx=10, pady=5, sticky="ew")

    def _init_content_area(self) -> None:
        """Initialize the main content frames."""
        self.main_area = ctk.CTkFrame(self, corner_radius=0, fg_color=COLOR_BG)
        self.main_area.grid(row=0, column=1, sticky="nsew")
        self.main_area.grid_columnconfigure(0, weight=1)
        self.main_area.grid_rowconfigure(0, weight=1)

        self.view_scan = self._create_scan_view()
        self.view_results = self._create_results_view()
        self.view_about = self._create_about_view()

    def _create_scan_view(self) -> ctk.CTkFrame:
        frame = ctk.CTkFrame(self.main_area, fg_color="transparent")
        frame.grid_columnconfigure(0, weight=1)
        
        # Title
        ctk.CTkLabel(
            frame, 
            text="COMMAND CENTER", 
            font=("Segoe UI", 28, "bold"), 
            text_color="white"
        ).grid(row=0, column=0, padx=30, pady=(30, 10), sticky="w")
        
        # Status Indicator
        status_frame = ctk.CTkFrame(frame, fg_color="#252525", corner_radius=15)
        status_frame.grid(row=1, column=0, padx=30, pady=10, sticky="ew")
        
        self.lbl_status_icon = ctk.CTkLabel(status_frame, text="🛡️", font=("Segoe UI", 40))
        self.lbl_status_icon.pack(side="left", padx=20, pady=20)
        
        self.lbl_status_text = ctk.CTkLabel(
            status_frame, 
            text="SYSTEM SECURE", 
            font=("Segoe UI", 20, "bold"), 
            text_color=COLOR_SUCCESS
        )
        self.lbl_status_text.pack(side="left", pady=20)

        # Action Button
        self.btn_start_scan = ctk.CTkButton(
            frame, 
            text="INITIATE DEEP SCAN", 
            font=("Segoe UI", 16, "bold"), 
            height=60,
            fg_color=COLOR_ACCENT, 
            text_color="black", 
            hover_color="#00b8cc",
            command=self.start_scan_thread
        )
        self.btn_start_scan.grid(row=2, column=0, padx=30, pady=30, sticky="ew")

        # Live Log Console
        self.log_box = ctk.CTkTextbox(
            frame, 
            font=("Consolas", 11), 
            fg_color="#0f0f0f", 
            text_color="#00ff00", 
            height=300
        )
        self.log_box.grid(row=3, column=0, padx=30, pady=10, sticky="nsew")
        self.log_box.insert("0.0", "> System initialized...\n> Ready for orders...\n")
        self.log_box.configure(state="disabled")
        
        # Progress Bar
        self.progress = ctk.CTkProgressBar(frame, height=5, progress_color=COLOR_ACCENT)
        self.progress.grid(row=4, column=0, padx=30, pady=(0, 30), sticky="ew")
        self.progress.set(0)

        return frame

    def _create_results_view(self) -> ctk.CTkFrame:
        frame = ctk.CTkFrame(self.main_area, fg_color="transparent")
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(1, weight=1)
        
        ctk.CTkLabel(
            frame, 
            text="DETECTED THREATS", 
            font=("Segoe UI", 24, "bold"), 
            text_color=COLOR_DANGER
        ).grid(row=0, column=0, padx=30, pady=20, sticky="w")
        
        self.results_scroll = ctk.CTkScrollableFrame(frame, fg_color="transparent")
        self.results_scroll.grid(row=1, column=0, padx=30, pady=10, sticky="nsew")
        
        return frame

    def _create_about_view(self) -> ctk.CTkFrame:
        frame = ctk.CTkFrame(self.main_area, fg_color="transparent")
        
        content = ctk.CTkFrame(frame, fg_color="#252525", corner_radius=20)
        content.pack(expand=True, fill="both", padx=50, pady=50)
        
        ctk.CTkLabel(content, text="SentinelHunter", font=("Orbitron", 30, "bold"), text_color=COLOR_ACCENT).pack(pady=(40, 10))
        ctk.CTkLabel(content, text="v3.5.0 (Community Release)", font=("Consolas", 14)).pack(pady=(0, 30))
        
        desc = (
            "Active Defense Tool developed to empower the cybersecurity community.\n"
            "Designed to detect anomalies, neutralize keyloggers, and protect digital privacy.\n\n"
            "Operational Modules:\n"
            "• Sentinel Process Monitor (Heuristic Analysis)\n"
            "• Network Watchdog (Traffic Inspection)\n"
            "• Registry Shield (Persistence Protection)\n"
        )
        
        ctk.CTkLabel(content, text=desc, font=("Segoe UI", 14), justify="center").pack(pady=20)
        ctk.CTkLabel(content, text="Community Contribution by zPcho", font=("Segoe UI", 16, "bold"), text_color="gray").pack(side="bottom", pady=40)
        
        return frame

    def show_view(self, view: ctk.CTkFrame) -> None:
        self.view_scan.grid_forget()
        self.view_results.grid_forget()
        self.view_about.grid_forget()
        view.grid(row=0, column=0, sticky="nsew")

    def show_scan_view(self) -> None: self.show_view(self.view_scan)
    def show_results_view(self) -> None: self.show_view(self.view_results)
    def show_about_view(self) -> None: self.show_view(self.view_about)

    def log(self, msg: str) -> None:
        self.after(0, lambda: self._append_log(msg))

    def _append_log(self, msg: str) -> None:
        self.log_box.configure(state="normal")
        self.log_box.insert("end", f"> {msg}\n")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    def start_scan_thread(self) -> None:
        if not is_admin():
            messagebox.showwarning(
                "Restricted Mode", 
                "Administrator privileges not detected.\n"
                "For effective defense, please run as Administrator."
            )
        
        self.btn_start_scan.configure(state="disabled", text="EXECUTING DEFENSE PROTOCOLS...", fg_color="gray")
        self.progress.start()
        self.lbl_status_text.configure(text="ANALYZING...", text_color="orange")
        self.lbl_status_icon.configure(text="⚠️")
        
        threading.Thread(target=self.run_scan, daemon=True).start()

    def run_scan(self) -> None:
        try:
            results = self.scanner.run_full_scan(self.log)
            self.after(0, lambda: self.finish_scan(results))
        except Exception as e:
            self.log(f"CRITICAL ERROR: {e}")
            self.after(0, lambda: self.finish_scan([]))

    def finish_scan(self, results: List[Dict]) -> None:
        self.progress.stop()
        self.progress.set(1)
        self.btn_start_scan.configure(state="normal", text="INITIATE DEEP SCAN", fg_color=COLOR_ACCENT)
        
        for widget in self.results_widgets:
            widget.destroy()
        self.results_widgets.clear()

        if results:
            self.lbl_status_text.configure(text=f"{len(results)} THREATS DETECTED", text_color=COLOR_DANGER)
            self.lbl_status_icon.configure(text="🚫")
            messagebox.showwarning("CRITICAL ALERT", f"{len(results)} potential attack vectors identified.\nCheck THREAT REPORT tab.")
            
            for threat in results:
                card = ResultCard(self.results_scroll, threat, self.handle_threat_action)
                card.pack(fill="x", padx=10, pady=5)
                self.results_widgets.append(card)
            
            self.show_results_view()
        else:
            self.lbl_status_text.configure(text="SYSTEM SECURE", text_color=COLOR_SUCCESS)
            self.lbl_status_icon.configure(text="🛡️")
            
            lbl = ctk.CTkLabel(self.results_scroll, text="Perimeter secure. No active anomalies detected.", font=("Segoe UI", 16))
            lbl.pack(pady=50)
            self.results_widgets.append(lbl)

    def handle_threat_action(self, threat: Dict, card_widget: ResultCard) -> None:
        if not is_admin():
            messagebox.showerror("Access Denied", "Administrator privileges required to neutralize this threat.")
            return

        if messagebox.askyesno("Confirm Neutralization", f"Execute elimination protocol on:\n{threat['name']}?"):
            success, msg = threat['action_func']() if 'action_func' in threat else (False, "Action undefined")
            
            if success:
                messagebox.showinfo("Threat Eliminated", msg)
                card_widget.destroy()
                self.log(f"TARGET NEUTRALIZED: {threat['name']}")
                
                current_count = len(self.results_widgets) - 1 
                if current_count <= 0:
                    self.lbl_status_text.configure(text="SYSTEM SECURE", text_color=COLOR_SUCCESS)
                    self.lbl_status_icon.configure(text="🛡️")
            else:
                messagebox.showerror("Protocol Failure", f"Could not neutralize: {msg}")

if __name__ == "__main__":
    app = SentinelHunterApp()
    app.mainloop()
