"""
Build Script for WindowsDefender Pro
Creates a Windows executable with admin privileges

Usage:
    python build_executable.py

Requirements:
    pip install pyinstaller
"""

import os
import sys
from pathlib import Path

def create_manifest():
    """Create admin manifest for elevated privileges"""
    manifest = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">
  <assemblyIdentity
    version="2.1.5.0"
    processorArchitecture="X86"
    name="WindowsDefenderPro"
    type="win32"
  />
  <description>Windows Defender Pro Optimizer</description>
  <trustInfo xmlns="urn:schemas-microsoft-com:asm.v3">
    <security>
      <requestedPrivileges>
        <requestedExecutionLevel level="requireAdministrator" uiAccess="false"/>
      </requestedPrivileges>
    </security>
  </trustInfo>
</assembly>
"""
    
    with open("admin.manifest", "w") as f:
        f.write(manifest)
    print("✓ Created admin.manifest")

def create_icon():
    """Instructions for icon (optional)"""
    print("\n📌 ICON (Optional):")
    print("   Place 'icon.ico' in this folder for custom icon")
    print("   Or the build will use default Windows icon")

def build_executable():
    """Build the executable using PyInstaller"""
    
    print("\n" + "="*60)
    print("  Building WindowsDefender Pro Executable")
    print("="*60 + "\n")
    
    # Check if pyinstaller is installed
    try:
        import PyInstaller
        print("✓ PyInstaller found")
    except ImportError:
        print("✗ PyInstaller not found!")
        print("\nInstalling PyInstaller...")
        os.system("pip install pyinstaller")
    
    # Create manifest
    create_manifest()
    create_icon()
    
    # Check if source file exists
    if not Path("malware_simulator_complete.py").exists():
        print("\n✗ ERROR: malware_simulator_complete.py not found!")
        print("   Make sure you're in the correct directory")
        sys.exit(1)
    
    print("\n🔨 Building executable...")
    print("   This may take 2-3 minutes...\n")
    
    # PyInstaller command
    # --onefile: Single executable
    # --windowed: No console window (GUI only)
    # --name: Output name
    # --icon: Application icon (if exists)
    # --manifest: Admin privileges manifest
    # --add-data: Include any additional files
    
    icon_option = "--icon=icon.ico" if Path("icon.ico").exists() else ""
    
    build_command = f"""pyinstaller --onefile --windowed \
        --name "WindowsDefenderPro" \
        {icon_option} \
        --manifest admin.manifest \
        --noconsole \
        --clean \
        malware_simulator_complete.py"""
    
    # For debugging, use --console instead of --noconsole
    # build_command = build_command.replace("--noconsole", "--console")
    
    os.system(build_command)
    
    print("\n" + "="*60)
    print("  Build Complete!")
    print("="*60)
    print(f"\n📁 Your executable is in: dist\\WindowsDefenderPro.exe")
    print("\n⚠️  IMPORTANT:")
    print("   - Right-click → Run as Administrator")
    print("   - Or it will auto-prompt for admin access")
    print("\n✓ Ready to use in FlareVM!")

def create_launcher_bat():
    """Create a batch file to run as admin"""
    bat_content = """@echo off
echo Starting WindowsDefender Pro with Admin Privileges...
echo.

REM Check if running as admin
net session >nul 2>&1
if %errorLevel% == 0 (
    echo Already running as Administrator
    start "" "%~dp0dist\\WindowsDefenderPro.exe"
) else (
    echo Requesting Administrator privileges...
    powershell -Command "Start-Process '%~dp0dist\\WindowsDefenderPro.exe' -Verb RunAs"
)
"""
    
    with open("Run_As_Admin.bat", "w") as f:
        f.write(bat_content)
    
    print("\n✓ Created Run_As_Admin.bat")
    print("   Double-click this to auto-run with admin privileges")

if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════════════════════╗
║   WindowsDefender Pro - Executable Builder              ║
║   Creates admin-privileged executable                   ║
╚══════════════════════════════════════════════════════════╝
""")
    
    build_executable()
    create_launcher_bat()
    
    print("\n" + "="*60)
    print("  Next Steps:")
    print("="*60)
    print("  1. Find: dist\\WindowsDefenderPro.exe")
    print("  2. Copy to FlareVM")
    print("  3. Right-click → Run as Administrator")
    print("  4. Or use: Run_As_Admin.bat")
    print("\n  Enjoy! 🚀")