#!/usr/bin/env python3
"""
Launcher script for the Molecular Structure Viewer
"""

import sys
import subprocess
import importlib.util

def check_dependency(module_name, package_name=None):
    """Check if a module is available"""
    if package_name is None:
        package_name = module_name
    
    spec = importlib.util.find_spec(module_name)
    if spec is None:
        print(f"❌ {package_name} is not installed")
        return False
    else:
        print(f"✅ {package_name} is available")
        return True

def install_dependency(package_name):
    """Install a package using pip"""
    print(f"Installing {package_name}...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
        return True
    except subprocess.CalledProcessError:
        print(f"Failed to install {package_name}")
        return False

def main():
    print("🔬 Molecular Structure Viewer Launcher")
    print("=" * 40)
    
    # Check dependencies
    print("\nChecking dependencies...")
    ase_available = check_dependency("ase", "ASE")
    
    if not ase_available:
        print("\nASE is required but not installed.")
        response = input("Would you like to install it now? (y/n): ").lower().strip()
        
        if response in ['y', 'yes']:
            if install_dependency("ase"):
                print("✅ ASE installed successfully!")
            else:
                print("❌ Failed to install ASE. Please install it manually:")
                print("   pip install ase")
                return
        else:
            print("Please install ASE manually using: pip install ase")
            return
    
    # Check tkinter (usually comes with Python)
    tkinter_available = check_dependency("tkinter", "tkinter")
    if not tkinter_available:
        print("❌ tkinter is not available. This is unusual as it comes with Python.")
        print("Please ensure you have a complete Python installation.")
        return
    
    print("\n✅ All dependencies are available!")
    print("Starting Molecular Structure Viewer...")
    print("-" * 40)
    
    # Import and run the viewer
    try:
        from viz import main as run_viewer
        run_viewer()
    except ImportError as e:
        print(f"❌ Error importing viewer: {e}")
        print("Make sure viz.py is in the current directory.")
    except Exception as e:
        print(f"❌ Error running viewer: {e}")

if __name__ == "__main__":
    main() 