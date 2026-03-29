import platform
import os
import subprocess
from datetime import datetime

def get_system_info():
    """Gather system information"""
    info = {}
    
    # OS and kernel
    info['os'] = platform.system()
    info['kernel'] = platform.release()
    
    # Hostname
    info['hostname'] = platform.node()
    
    # CPU - use wmic for better results on Windows
    try:
        result = subprocess.run(['wmic', 'cpu', 'get', 'name'], 
                               capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            cpu_name = result.stdout.strip().split('\n')[1]
            info['cpu'] = cpu_name if cpu_name else 'Unknown'
        else:
            info['cpu'] = platform.processor() or 'Unknown'
    except:
        info['cpu'] = platform.processor() or 'Unknown'
    
    # Python version
    info['python'] = platform.python_version()
    
    # Architecture
    info['arch'] = platform.machine()
    
    # Uptime (Windows)
    try:
        result = subprocess.run(['wmic', 'os', 'get', 'lasbootuptime'], 
                               capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            info['uptime'] = 'N/A'
        else:
            info['uptime'] = 'N/A'
    except:
        info['uptime'] = 'N/A'
    
    return info

def display_neofetch():
    """Display system info in neofetch style"""
    info = get_system_info()
    
    # ANSI color code for blue
    BLUE = '\033[94m'
    RESET = '\033[0m'
    
    logo = [
        "             ⣸⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀  ⠀⠀⠀⠀⢰⣿⣿⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
        "           ⢠⣿⣿⣿⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⢿⣿⣿⣿⣿⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣷⣤⣙⢻⣿⣿⣿⣿⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⠀⠀⢀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡀⠀⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⠀⢠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⡄⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⢠⣿⣿⣿⣿⣿⡿⠛⠛⠿⣿⣿⣿⣿⣿⡄⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⢠⣿⣿⣿⣿⣿⠏⠀⠀⠀⠀⠙⣿⣿⣿⣿⣿⡄⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⣰⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⢿⣿⣿⣿⣿⠿⣆⠀⠀⠀⠀",
        "⠀⠀⠀⣴⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣷⣦⡀⠀⠀⠀",
        "⠀⢀⣾⣿⣿⠿⠟⠛⠋⠉⠉⠀⠀⠀⠀⠀⠀⠉⠉⠙⠛⠻⠿⣿⣿⣷⡀⠀",
        "⣠⠟⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠻⣄"
    ]
    
    info_lines = [
        "=" * 50,
        f"  {info['hostname']}",
        "=" * 50,
        f"OS:       {info['os']} {info['arch']}",
        f"Kernel:   {info['kernel']}",
        f"CPU:      {info['cpu']}",
        f"Python:   {info['python']}",
        f"Uptime:   {info['uptime']}",
        "=" * 50
    ]
    
    print()
    for i in range(max(len(logo), len(info_lines))):
        logo_part = f"{BLUE}{logo[i]}{RESET}" if i < len(logo) else " " * 50
        info_part = info_lines[i] if i < len(info_lines) else ""
        print(f"{logo_part}  {info_part}")
    print()

if __name__ == '__main__':
    while True:
        display_neofetch()
        input("Press Enter to restart neofetch (or Ctrl+C to exit)...")
