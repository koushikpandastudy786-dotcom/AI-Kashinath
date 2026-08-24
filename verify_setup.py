"""
Kashinath Institute AI Chatbot - Verification Script
Tests all components before running the full application
"""

import sys
import subprocess
from pathlib import Path

def print_section(title):
    """Print a formatted section title"""
    print(f"\n{'='*50}")
    print(f"  {title}")
    print(f"{'='*50}\n")

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    print("✓ Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"  ✅ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"  ❌ Python {version.major}.{version.minor} - FAILED (Need 3.8+)")
        return False

def check_dependencies():
    """Check if all required packages are installed"""
    print("✓ Checking required packages...")
    
    required = {
        'flask': 'Flask',
        'pyttsx3': 'pyttsx3',
        'speech_recognition': 'SpeechRecognition',
        'sklearn': 'scikit-learn',
        'numpy': 'NumPy'
    }
    
    all_ok = True
    for module, name in required.items():
        try:
            __import__(module)
            print(f"  ✅ {name} - OK")
        except ImportError:
            print(f"  ❌ {name} - NOT INSTALLED")
            all_ok = False
    
    if not all_ok:
        print("\n  Install missing packages with:")
        print("  pip install -r requirements.txt")
    
    return all_ok

def check_files():
    """Check if all necessary files exist"""
    print("✓ Checking project files...")
    
    required_files = {
        'app.py': 'Flask application',
        'requirements.txt': 'Dependencies file',
        'templates/index.html': 'Web interface',
        'static/style.css': 'Stylesheet',
        'static/script.js': 'JavaScript code',
        'README.md': 'Documentation',
        'config.ini': 'Configuration'
    }
    
    all_ok = True
    for filename, description in required_files.items():
        path = Path(filename)
        if path.exists():
            size = path.stat().st_size
            print(f"  ✅ {filename:<25} - {description} ({size} bytes)")
        else:
            print(f"  ❌ {filename:<25} - NOT FOUND")
            all_ok = False
    
    return all_ok

def check_database():
    """Check if database file exists or can be created"""
    print("✓ Checking database...")
    
    db_file = Path('kashinath_knowledge.db')
    if db_file.exists():
        size = db_file.stat().st_size
        print(f"  ✅ Database exists ({size} bytes)")
        return True
    else:
        print(f"  ℹ️  Database will be created on first run")
        return True

def check_port():
    """Check if port 5000 is available"""
    print("✓ Checking port 5000...")
    
    import socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('127.0.0.1', 5000))
    sock.close()
    
    if result != 0:
        print(f"  ✅ Port 5000 - AVAILABLE")
        return True
    else:
        print(f"  ❌ Port 5000 - ALREADY IN USE")
        print(f"  Close the application using port 5000 or change the port in app.py")
        return False

def run_diagnostics():
    """Run all diagnostic checks"""
    print_section("KASHINATH AI CHATBOT - SYSTEM VERIFICATION")
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Project Files", check_files),
        ("Database", check_database),
        ("Port Availability", check_port),
    ]
    
    results = {}
    for check_name, check_func in checks:
        try:
            results[check_name] = check_func()
        except Exception as e:
            print(f"  ❌ Error: {str(e)}")
            results[check_name] = False
    
    print_section("VERIFICATION SUMMARY")
    
    for check_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {check_name}")
    
    all_passed = all(results.values())
    
    print(f"\n{'='*50}")
    if all_passed:
        print("🎉 All checks passed! Ready to launch!\n")
        print("Run the chatbot with:")
        print("  python app.py\n")
        print("Then open: http://localhost:5000")
    else:
        print("⚠️  Some checks failed. Please fix the issues above.\n")
        print("Common fixes:")
        print("  1. Install Python 3.8+: https://www.python.org/")
        print("  2. Install packages: pip install -r requirements.txt")
        print("  3. Close applications using port 5000")
    
    print(f"{'='*50}\n")
    
    return all_passed

def main():
    """Main function"""
    try:
        success = run_diagnostics()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Verification cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {str(e)}")
        sys.exit(1)

if __name__ == '__main__':
    main()
