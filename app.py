# 🛡️ System Shield - Desktop Security Application
# Bilgisayarını tarar, temizler, korur

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import psutil
import os
import shutil
import threading
from datetime import datetime
import subprocess

# =============== RAT/PORT LIST ===============
MALICIOUS_PORTS = {
    4444: "Metasploit RAT", 5555: "Android ADB / Trojan",
    6666: "DarkComet RAT", 6667: "IRC Bot",
    12345: "NetBus RAT", 12346: "NetBus RAT (alt)",
    17300: "Kuang2 RAT", 27374: "SubSeven RAT",
    31337: "BackOrifice RAT", 54321: "PCAnywhere / Trojan",
    555: "Phage RAT", 777: "Unreal IRCd Trojan",
    2140: "DeepThroat", 3150: "DeepThroat (alt)",
    4044: "FileSeal RAT", 4321: "BoBo RAT",
    6969: "GateCrasher", 8080: "HTTP Proxy / Trojan",
    12345: "NetBus", 20034: "NetBus 2.0",
    21544: "GirlFriend RAT", 22222: "RAdmin / Prosiak",
    31337: "BackOrifice", 31338: "BackOrifice (alt)",
    65000: "Devil RAT"
}

SUSPICIOUS_PROCESSES = [
    "netcat", "nc.exe", "nmap.exe", "wireshark.exe",
    "procmon.exe", "tcpview.exe", "cain.exe", "abel.exe",
]

class SystemShield:
    def __init__(self, root):
        self.root = root
        self.root.title("🛡️ System Shield - Security Scanner")
        self.root.geometry("900x650")
        self.root.configure(bg="#1a1a2e")
        
        # Set icon
        try:
            self.root.iconbitmap(default='')
        except:
            pass
        
        self.setup_ui()
        self.results = {}
        
    def setup_ui(self):
        # Header
        header = tk.Frame(self.root, bg="#16213e", height=80)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        title = tk.Label(header, text="🛡️ System Shield", 
                        font=("Arial", 24, "bold"), bg="#16213e", fg="#00d4ff")
        title.pack(side="left", padx=20, pady=15)
        
        subtitle = tk.Label(header, text="Security Scanner & System Cleaner",
                          font=("Arial", 10), bg="#16213e", fg="#8899aa")
        subtitle.pack(side="left", padx=5, pady=20)
        
        # Buttons Frame
        btn_frame = tk.Frame(self.root, bg="#1a1a2e", height=60)
        btn_frame.pack(fill="x", padx=10, pady=10)
        
        self.scan_btn = tk.Button(btn_frame, text="🔍 Hızlı Tarama", 
                                 font=("Arial", 12, "bold"), bg="#00d4ff", fg="white",
                                 padx=20, pady=8, border=0, cursor="hand2",
                                 command=self.start_scan)
        self.scan_btn.pack(side="left", padx=5)
        
        self.clean_btn = tk.Button(btn_frame, text="🧹 Temp Temizle", 
                                  font=("Arial", 12, "bold"), bg="#ff6b6b", fg="white",
                                  padx=20, pady=8, border=0, cursor="hand2",
                                  command=self.clean_temp)
        self.clean_btn.pack(side="left", padx=5)
        
        self.clear_btn = tk.Button(btn_frame, text="🗑️ Sonuçları Temizle",
                                  font=("Arial", 10), bg="#2a2a4a", fg="#aaa",
                                  padx=15, pady=5, border=0, cursor="hand2",
                                  command=self.clear_results)
        self.clear_btn.pack(side="right", padx=5)
        
        # Stats Frame
        stats_frame = tk.Frame(self.root, bg="#1a1a2e")
        stats_frame.pack(fill="x", padx=10, pady=5)
        
        self.stats_ports = tk.Label(stats_frame, text="🔌 Port: 0", 
                                    font=("Arial", 11), bg="#16213e", fg="#ff6b6b",
                                    padx=15, pady=8, relief="flat")
        self.stats_ports.pack(side="left", padx=5)
        
        self.stats_procs = tk.Label(stats_frame, text="⚠️ Process: 0", 
                                     font=("Arial", 11), bg="#16213e", fg="#ffd740",
                                     padx=15, pady=8, relief="flat")
        self.stats_procs.pack(side="left", padx=5)
        
        self.stats_startup = tk.Label(stats_frame, text="🚀 Startup: 0",
                                      font=("Arial", 11), bg="#16213e", fg="#00d4ff",
                                      padx=15, pady=8, relief="flat")
        self.stats_startup.pack(side="left", padx=5)
        
        self.stats_temp = tk.Label(stats_frame, text="🗑️ Temp: 0 MB",
                                   font=("Arial", 11), bg="#16213e", fg="#00e676",
                                   padx=15, pady=8, relief="flat")
        self.stats_temp.pack(side="left", padx=5)
        
        # Output Area
        output_frame = tk.Frame(self.root, bg="#0a0e17")
        output_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.output = scrolledtext.ScrolledText(output_frame, 
                                                bg="#0a0e17", fg="#e0e0e0",
                                                font=("Consolas", 10), 
                                                insertbackground="white",
                                                border=0, wrap="word")
        self.output.pack(fill="both", expand=True)
        
        # Footer
        footer = tk.Label(self.root, text="Made with ❤️ by Cihad - Local Security Tool",
                         font=("Arial", 9), bg="#16213e", fg="#444",
                         height=2)
        footer.pack(fill="x", side="bottom")
        
        # Welcome message
        self.log("="*60)
        self.log("     🛡️ System Shield - Security Scanner'a Hoş Geldin!")
        self.log("="*60)
        self.log("")
        self.log("📌 Yapabileceklerin:")
        self.log("   • 🔍 Hızlı Tarama - Bilgisayarını RAT ve tehditlere karşı tara")
        self.log("   • 🧹 Temp Temizle - Gereksiz geçici dosyaları sil")
        self.log("   • 🚀 Başlangıç programlarını listele")
        self.log("")
        self.log("👉 Başlamak için 'Hızlı Tarama' butonuna bas!")
        self.log("")
        
    def log(self, text):
        """Add text to output"""
        self.output.insert(tk.END, text + "\n")
        self.output.see(tk.END)
        self.root.update()
        
    def log_colored(self, text, color="#e0e0e0"):
        """Add colored text"""
        self.output.insert(tk.END, text + "\n")
        self.output.see(tk.END)
        self.root.update()
        
    def clear_results(self):
        self.output.delete(1.0, tk.END)
        self.log("✅ Sonuçlar temizlendi.")
        
    def start_scan(self):
        """Start scan in a separate thread to not freeze UI"""
        self.scan_btn.config(state="disabled", text="⏳ Taranıyor...")
        self.log("\n⏳ Tarama başlatılıyor...\n")
        thread = threading.Thread(target=self.run_scan)
        thread.daemon = True
        thread.start()
        
    def run_scan(self):
        """Run all scans"""
        try:
            self.scan_ports()
            self.scan_processes()
            self.scan_startup()
            self.scan_temp()
            
            self.log("")
            self.log("="*60)
            self.log("     ✅ TARAMA TAMAMLANDI!")
            self.log(f"     🔌 Şüpheli Port: {self.results.get('ports', 0)}")
            self.log(f"     ⚠️ Şüpheli Process: {self.results.get('processes', 0)}")
            self.log(f"     🚀 Başlangıç Programı: {self.results.get('startup', 0)}")
            self.log(f"     🗑️ Temp Dosya: {self.results.get('temp_mb', 0)} MB")
            self.log("="*60)
            self.log("")
            self.log("💡 İpucu: Çok fazla başlangıç programı varsa")
            self.log("   bilgisayarın yavaş açılabilir. Görev Yöneticisi'nden")
            self.log("   gereksiz olanları devre dışı bırakabilirsin.")
            
        except Exception as e:
            self.log(f"❌ Hata: {str(e)}")
        finally:
            self.scan_btn.config(state="normal", text="🔍 Hızlı Tarama")
    
    def scan_ports(self):
        """Scan for malicious ports"""
        self.log(f"\n{'─'*50}")
        self.log(f"📡 [1/4] Şüpheli Portlar taranıyor...")
        
        count = 0
        try:
            for conn in psutil.net_connections():
                if conn.status == 'LISTEN' and conn.laddr:
                    port = conn.laddr.port
                    if port in MALICIOUS_PORTS:
                        proc_name = "Bilinmiyor"
                        try:
                            proc_name = psutil.Process(conn.pid).name() if conn.pid else "System"
                        except:
                            pass
                        self.log(f"   🔴 Port {port} AÇIK → {MALICIOUS_PORTS[port]} (PID: {conn.pid}, {proc_name})")
                        count += 1
        except:
            pass
        
        self.results['ports'] = count
        self.stats_ports.config(text=f"🔌 Port: {count}")
        
        if count == 0:
            self.log(f"   ✅ Şüpheli port bulunamadı. Güvendesin!")
        
    def scan_processes(self):
        """Scan for suspicious processes"""
        self.log(f"\n{'─'*50}")
        self.log(f"⚠️  [2/4] Şüpheli Process'ler taranıyor...")
        
        count = 0
        for proc in psutil.process_iter(['pid', 'name', 'memory_percent']):
            try:
                name = proc.info['name'].lower() if proc.info['name'] else ""
                for sus in SUSPICIOUS_PROCESSES:
                    if sus.lower() in name:
                        ram = round(proc.info['memory_percent'] or 0, 1)
                        self.log(f"   ⚠️  {proc.info['name']} (PID: {proc.info['pid']}, RAM: %{ram})")
                        count += 1
                        break
            except:
                pass
        
        self.results['processes'] = count
        self.stats_procs.config(text=f"⚠️ Process: {count}")
        
        if count == 0:
            self.log(f"   ✅ Şüpheli process bulunamadı.")
    
    def scan_startup(self):
        """Scan startup programs"""
        self.log(f"\n{'─'*50}")
        self.log(f"🚀 [3/4] Başlangıç Programları taranıyor...")
        
        count = 0
        startup_paths = [
            os.path.expandvars(r"%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"),
            r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Startup"
        ]
        
        for path in startup_paths:
            if os.path.exists(path):
                for file in os.listdir(path):
                    self.log(f"   📌 {file}")
                    count += 1
        
        # Registry check
        try:
            result = subprocess.run(
                ['reg', 'query', 'HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run'],
                capture_output=True, text=True, timeout=5
            )
            for line in result.stdout.split('\n'):
                line = line.strip()
                if line and 'REG_' in line:
                    parts = line.split('REG_')[0].strip()
                    if parts:
                        self.log(f"   📌 [Registry] {parts}")
                        count += 1
        except:
            pass
        
        self.results['startup'] = count
        self.stats_startup.config(text=f"🚀 Startup: {count}")
        
        if count == 0:
            self.log(f"   ✅ Başlangıç programı bulunamadı.")
    
    def scan_temp(self):
        """Scan temp files"""
        self.log(f"\n{'─'*50}")
        self.log(f"🗑️  [4/4] Geçici Dosyalar taranıyor...")
        
        total_size = 0
        file_count = 0
        temp_paths = [
            os.environ.get('TEMP', ''),
            os.environ.get('TMP', ''),
        ]
        
        for path in temp_paths:
            if path and os.path.exists(path):
                for root, dirs, files in os.walk(path):
                    for f in files[:200]:
                        try:
                            fp = os.path.join(root, f)
                            if os.path.isfile(fp):
                                total_size += os.path.getsize(fp)
                                file_count += 1
                        except:
                            pass
        
        size_mb = round(total_size / (1024 * 1024), 1)
        self.results['temp_mb'] = size_mb
        self.results['temp_count'] = file_count
        self.stats_temp.config(text=f"🗑️ Temp: {size_mb} MB")
        
        self.log(f"   📊 {file_count} dosya, {size_mb} MB")
        
        if size_mb > 100:
            self.log(f"   ⚠️  Çok fazla geçici dosya var! 'Temp Temizle' butonunu kullan.")
        elif size_mb > 0:
            self.log(f"   📝 Az miktarda geçici dosya var. İstersen temizleyebilirsin.")
        else:
            self.log(f"   ✅ Geçici dosya yok.")
    
    def clean_temp(self):
        """Clean temp files"""
        if not messagebox.askyesno("Temizlik", "Geçici dosyaları silmek istediğine emin misin?"):
            return
            
        self.clean_btn.config(state="disabled", text="⏳ Temizleniyor...")
        self.log(f"\n{'─'*50}")
        self.log(f"🧹 Geçici dosyalar temizleniyor...")
        
        deleted = 0
        freed_mb = 0
        temp_paths = [
            os.environ.get('TEMP', ''),
            os.environ.get('TMP', ''),
        ]
        
        for path in temp_paths:
            if path and os.path.exists(path):
                for item in os.listdir(path):
                    item_path = os.path.join(path, item)
                    try:
                        if os.path.isfile(item_path):
                            freed_mb += os.path.getsize(item_path) / (1024 * 1024)
                            os.remove(item_path)
                            deleted += 1
                        elif os.path.isdir(item_path):
                            shutil.rmtree(item_path, ignore_errors=True)
                            deleted += 1
                    except:
                        pass
        
        self.log(f"   ✅ {deleted} öğe silindi, {round(freed_mb, 1)} MB boşaltıldı!")
        self.log(f"{'─'*50}\n")
        
        self.clean_btn.config(state="normal", text="🧹 Temp Temizle")
        
        # Update stats
        self.scan_temp()

# =============== RUN ===============
if __name__ == "__main__":
    root = tk.Tk()
    app = SystemShield(root)
    root.mainloop()