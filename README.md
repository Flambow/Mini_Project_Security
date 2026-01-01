# WindowsDefender Pro - Realistic Stealth Malware Simulation


---

## ⚠️ EDUCATIONAL PURPOSE ONLY

This software demonstrates realistic malware behavior in controlled environments (FlareVM). It implements true stealth techniques used by real-world malware to teach cybersecurity concepts through hands-on experience.

**DO NOT use on production systems or without explicit authorization.**

---

## 🎯 Project Overview

**WindowsDefender Pro** is a sophisticated educational malware simulation that differs from typical demonstrations by implementing **TRUE STEALTH** - the victim sees only legitimate security software while malware operates hidden in the background.

### What Makes This Unique

Unlike standard malware demos that show all controls to users, this simulation:

- ✅ **Looks 100% legitimate** - No visible malware controls
- ✅ **Automatic trigger** - Ransomware activates after "optimization"
- ✅ **Hidden developer mode** - Accessible only via secret shortcut
- ✅ **Social engineering** - Demonstrates how victims are actually deceived
- ✅ **Realistic behavior** - Exactly how real-world malware operates

---

## 🔥 Key Features

### Victim Perspective (What They See)

```
✓ Security Scanner - Antivirus-like interface
✓ System Optimizer - Performance improvement tool
✓ About - Professional company information

NO malware controls visible
NO suspicious buttons
NO advanced settings
```

### Hidden Malware Capabilities

1. **Anti-Analysis & Evasion**
   - VM detection (VirtualBox, VMware, QEMU, Hyper-V)
   - Sandbox detection (resource analysis)
   - Analysis tool detection (Wireshark, ProcessHacker, debuggers)
   - Timing checks (sandbox time acceleration)

2. **Persistence Mechanisms**
   - Windows Startup folder injection
   - Registry Run key entries (simulated)
   - Scheduled task creation (simulated)
   - Multiple redundant persistence methods

3. **File System Reconnaissance**
   - Scans Documents, Desktop, Downloads folders
   - Identifies valuable file types (.txt, .doc, .pdf, .jpg, .png, etc.)
   - Maps file system structure
   - Logs all discovered targets

4. **Ransomware Simulation**
   - XOR encryption (educational, reversible)
   - File renaming with .wdlocked extension
   - **Safety feature**: .original backups created automatically
   - Ransom note generation in target folders
   - One-click decryption capability

5. **Self-Propagation**
   - Copies to Temp and Public folders
   - Demonstrates worm-like behavior
   - Strategic location targeting

6. **Comprehensive Logging**
   - JSON-formatted activity logs
   - Timestamps for all actions
   - Category-based organization
   - Complete audit trail for forensic analysis

### Developer Access (Hidden)

**Access Method**:
- **Keyboard Shortcut**: `Ctrl+Shift+D`
- **Password**: `dev2025`

**Developer Panel Features**:
- Real-time malware status
- Activity logs (hidden from victim)
- Manual ransomware trigger
- Decryption controls
- Complete operation visibility

---

## 📦 Installation & Setup

### Prerequisites

- **Operating System**: Windows 10/11 (FlareVM recommended)
- **Python**: 3.8 or higher
- **Administrator Privileges**: Required for full system access

### Step 1: Install Dependencies

```bash
pip install PyQt5==5.15.10
pip install psutil==5.9.6
pip install pywin32==306
```

### Step 2: Verify Installation

```bash
python -c "import PyQt5; print('PyQt5: OK')"
python -c "import psutil; print('psutil: OK')"
python -c "import win32api; print('pywin32: OK')"
```

### Step 3: Run the Application

```bash
# Run Python script
python COMPLETE_malware_stealth.py

# The application will:
# 1. Request Administrator privileges (if needed)
# 2. Launch with legitimate interface
# 3. Show welcome message with developer access hint
```

---

## 🎮 Usage Guide

### For Victim Perspective (Understanding Deception)

1. **Launch** the application (as Administrator)
2. **Navigate** to "System Optimizer" tab
3. **Click** "Optimize My System"
4. **Observe** innocent progress messages:
   - "Analyzing system performance..."
   - "Optimizing startup programs..."
   - "Cleaning temporary files..."
5. **See** success message: "Optimization complete!"
6. **Reality**: Files were encrypted, persistence established, malware propagated
7. **Victim knows**: NOTHING!

### For Developer Perspective (Accessing Controls)

1. **Launch** the application
2. **Press** `Ctrl+Shift+D` (or enter password when prompted)
3. **Enter** password: `dev2025`
4. **Developer tab** appears with:
   - Malware status display
   - Real-time activity logs
   - Manual ransomware trigger
   - Decryption controls

### Testing & Demonstration

**Create test files**:
```powershell
cd ~\Documents
mkdir TestFiles
cd TestFiles
1..10 | ForEach-Object { "Test content $_" > "test$_.txt" }
```

**Run simulation**:
1. Click "Optimize My System"
2. Wait for completion
3. Check `Documents\TestFiles` folder
4. Files will have `.wdlocked` extension
5. `.original` backups present (safety feature)
6. `READ_ME_NOW.txt` ransom note created

**Decrypt files**:
1. Access developer mode (`Ctrl+Shift+D`)
2. Click "Decrypt All Files" button
3. All files restored to original state

---

## 🔧 Configuration

Edit the `Config` class to customize behavior:

```python
class Config:
    # Stealth settings
    TRIGGER_AFTER_OPTIMIZATION = True  # Auto-trigger ransomware?
    STEALTH_MODE = True                # Hide malicious UI?
    ENCRYPTION_DELAY = 5               # Seconds before encryption
    DEVELOPER_PASSWORD = "dev2025"     # Change this!
    
    # Ransomware limits (for safety)
    TARGET_EXTENSIONS = ['.txt', '.doc', '.docx', '.pdf', ...]
    
    # Target directories
    TARGET_DIRS = [
        BASE_DIR / "Documents",
        BASE_DIR / "Desktop",
        BASE_DIR / "Downloads",
    ]
```

---

## 📊 How It Works

### Automatic Trigger Flow

```
User clicks "Optimize My System"
           ↓
Shows: "Analyzing system performance..."
           ↓
HIDDEN: VM detection, persistence, reconnaissance
           ↓
Shows: "Cleaning temporary files..."
           ↓
HIDDEN: Self-propagation
           ↓
Shows: "Applying security updates..."
           ↓
HIDDEN: 5-second delay
           ↓
HIDDEN: RANSOMWARE ACTIVATES
           ↓
Shows: "Optimization complete!"
           ↓
Victim believes system was optimized
           ↓
Reality: Files encrypted, persistence established
```

### Developer Mode Architecture

```
Normal View (Victim)          Developer View (Hidden)
├── Security Scanner          ├── Security Scanner
├── System Optimizer          ├── System Optimizer  
└── About                     ├── About
                              └── Developer (Ctrl+Shift+D)
                                  ├── Malware Status
                                  ├── Activity Logs
                                  ├── Manual Controls
                                  └── Decryption
```

---

## 🎥 Video Demonstration

Your video should demonstrate:

1. **Victim Perspective** (no developer mode)
   - Show legitimate-looking interface
   - Click "Optimize My System"
   - Show innocent progress messages
   - Show success message

2. **The Reveal**
   - Press `Ctrl+Shift+D`
   - Enter developer password
   - Show hidden malware status
   - Display encrypted files in File Explorer
   - Show ransom note

3. **Code Explanation**
   - Show automatic trigger configuration
   - Explain stealth architecture
   - Highlight social engineering design

4. **Decryption**
   - Decrypt all files
   - Verify restoration

**Duration**: 3-6 minutes  
**Language**: English  
**See**: `VIDEO_SCRIPT_STEALTH.md` for complete script

---

## 📁 Log File Analysis

All activities are logged to:
```
C:\Users\[YourName]\AppData\Local\WDPro\system_log.json
```

**Log Structure**:
```json
{
  "session_start": "2025-12-31T10:00:00",
  "session_end": "2025-12-31T10:05:30",
  "total_actions": 67,
  "logs": [
    {
      "timestamp": "2025-12-31T10:00:15",
      "category": "Stealth",
      "action": "VM Detection",
      "details": "Hidden from user",
      "status": "success"
    },
    {
      "timestamp": "2025-12-31T10:00:45",
      "category": "Ransomware",
      "action": "Encrypted",
      "details": "test1.txt",
      "status": "success"
    }
  ]
}
```

---

## 🔒 Safety Features

### Built-in Protections

1. **Automatic Backups**
   - All encrypted files have `.original` backups
   - Real malware would delete these
   - Demonstrates importance of offline backups

2. **Reversible Encryption**
   - Simple XOR cipher (educational demonstration)
   - One-click decryption in developer mode
   - No permanent data loss

3. **Limited Scope**
   - Maximum 10 files encrypted by default
   - Configurable file type targets
   - Restricted to user directories

4. **Simulated Operations**
   - Registry modifications simulated (not executed)
   - Scheduled tasks logged (not created)
   - Emphasizes understanding over actual system modification

---

## 🎓 Educational Value

### What This Demonstrates

1. **Social Engineering**
   - How victims are deceived by legitimate-looking software
   - The psychology of trust exploitation
   - Why user awareness training is critical

2. **Malware Stealth Techniques**
   - Hidden functionality implementation
   - Automatic trigger mechanisms
   - Progress message deception

3. **Attack Lifecycle**
   - Initial access (user launches application)
   - Persistence establishment
   - Reconnaissance and target identification
   - Payload execution (ransomware)
   - Command and control (developer panel)

4. **Defense Concepts**
   - Importance of behavioral analysis
   - Why signature-based detection fails
   - Value of offline backups
   - Need for least-privilege execution

### Learning Outcomes

After studying this project, students understand:
- ✅ How real malware deceives users
- ✅ Why social engineering is the primary attack vector
- ✅ The importance of defense-in-depth strategies
- ✅ How to analyze malware behavior
- ✅ The critical role of backups in ransomware defense

---

## 🚀 Building Executable

To create a Windows executable with admin privileges:

```bash
# Install PyInstaller
pip install pyinstaller

# Build executable
pyinstaller --onefile \
            --windowed \
            --name "WindowsDefenderPro_Stealth" \
            --manifest admin.manifest \
            --clean \
            COMPLETE_malware_stealth.py

# Output location
dist\WindowsDefenderPro_Stealth.exe
```

**Run as Administrator**:
- Right-click → Run as Administrator
- Or double-click (UAC will prompt automatically)

---

## 🐛 Troubleshooting

### Issue: Developer mode won't activate

**Solution**: 
- Ensure you're pressing `Ctrl+Shift+D` (all three keys)
- Password is case-sensitive: `dev2025`
- Try using the password prompt method

### Issue: No files encrypted

**Solution**:
- Create test files in Documents/Desktop
- Verify file extensions match `TARGET_EXTENSIONS`
- Check logs in `%LOCALAPPDATA%\WDPro\system_log.json`

### Issue: "Access Denied" errors

**Solution**:
- Run as Administrator
- Check Windows Defender hasn't blocked the app
- Add folder exclusion in Windows Security

### Issue: Application won't start

**Solution**:
```bash
# Verify dependencies
pip install --upgrade PyQt5 psutil pywin32

# Check Python version
python --version  # Should be 3.8+

# Run from command line to see errors
python COMPLETE_malware_stealth.py
```

---

## 📝 Project Submission Checklist

**Before Deadline (03/01/2026 23:59)**:

- [ ] Code runs without errors in FlareVM
- [ ] All features tested and working
- [ ] Video recorded (3-6 minutes, English)
- [ ] Screenshots captured:
  - [ ] Victim interface (3 tabs only)
  - [ ] "Optimization" in progress
  - [ ] Developer mode access (Ctrl+Shift+D)
  - [ ] Malware status display
  - [ ] Encrypted files in File Explorer
  - [ ] Ransom note content
  - [ ] Decryption process
  - [ ] Restored files
- [ ] README.md complete
- [ ] Sample logs exported
- [ ] Code well-commented
- [ ] Everything packaged in ZIP

**Submission Package Structure**:
```
MalwareProject_Submission/
├── COMPLETE_malware_stealth.py     (Source code)
├── README_STEALTH.md               (This file)
├── VIDEO_SCRIPT_STEALTH.md         (Video script)
├── requirements.txt                (Dependencies)
├── screenshots/
│   ├── 01_victim_interface.png
│   ├── 02_optimization_progress.png
│   ├── 03_developer_access.png
│   ├── 04_malware_status.png
│   ├── 05_encrypted_files.png
│   ├── 06_ransom_note.png
│   ├── 07_decryption.png
│   └── 08_restored_files.png
├── logs/
│   └── sample_system_log.json
└── video_demonstration.mp4
```

---

## ⚖️ Legal & Ethical Disclaimer

This software is created **exclusively for educational purposes** :

### DO NOT:
- ❌ Use on any system without explicit authorization
- ❌ Deploy outside controlled VM environments (FlareVM)
- ❌ Distribute without educational context
- ❌ Modify for malicious purposes
- ❌ Test on production networks or systems
- ❌ Use to harm others in any way

### Ethical Responsibilities:
- ✅ Use only in isolated VMs
- ✅ Never target real user data
- ✅ Respect privacy and legal boundaries
- ✅ Report vulnerabilities responsibly
- ✅ Understand legal implications of unauthorized access

**By using this software, you agree to use it solely for educational purposes under proper academic supervision.**

---

## 📚 References

### MITRE ATT&CK Techniques Demonstrated

- **T1204.002** - User Execution: Malicious File
- **T1547.001** - Boot or Logon Autostart Execution: Registry Run Keys
- **T1082** - System Information Discovery
- **T1083** - File and Directory Discovery
- **T1486** - Data Encrypted for Impact
- **T1497** - Virtualization/Sandbox Evasion

### Further Reading

1. **Malware Analysis**
   - Practical Malware Analysis (Michael Sikorski & Andrew Honig)
   - The Art of Memory Forensics
   - Malware Analyst's Cookbook

2. **Social Engineering**
   - The Art of Deception (Kevin Mitnick)
   - Social Engineering: The Science of Human Hacking

3. **Ransomware Research**
   - MITRE ATT&CK Ransomware Knowledge Base
   - NIST Ransomware Risk Management Framework

---

## 👨‍💻 Author

**[Amine Ben Amara]**  

---

## 📄 License

This project is created for academic purposes only. All rights reserved for The Producer of this Repo.

---

## 🎯 Key Takeaway

**"Real malware doesn't advertise itself. This simulation demonstrates TRUE stealth - showing how attackers deceive victims through social engineering and hidden functionality. Understanding deception is the first step in building effective defenses."**

---

**Last Updated**: December 31, 2025  
**Version**: 2.1.5 (Stealth Edition)  
**Status**: ✅ Ready for Submission

---

## 🔐 Quick Reference

**Developer Access**:
- Shortcut: `Ctrl+Shift+D`
- Password: `dev2025`

**Log Location**:
- `%LOCALAPPDATA%\WDPro\system_log.json`

**Test Files**:
- Create in: `Documents\TestFiles`
- Use extensions: .txt, .doc, .pdf, .jpg, .png

**Safety**:
- Backups: `.original` files
- Decryption: Developer panel
- Reversible: 100%

---

**This is how real malware operates. This is why cybersecurity matters.** 🛡️