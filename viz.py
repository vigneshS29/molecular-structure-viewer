import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from ase.io import read
from ase.visualize import view
import sys
import os
from pathlib import Path
import threading

class StructureViewerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Molecular Structure Viewer")
        self.root.geometry("600x400")
        self.root.configure(bg='#f0f0f0')
        
        # Set up the main frame
        self.main_frame = ttk.Frame(root, padding="20")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(self.main_frame, text="Molecular Structure Viewer", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # File selection section
        self.setup_file_selection()
        
        # Recent files section
        self.setup_recent_files()
        
        # Status bar
        self.setup_status_bar()
        
        # Drag and drop support
        self.setup_drag_drop()
        
        # Recent files list
        self.recent_files = []
        self.load_recent_files()

    def setup_file_selection(self):
        # File path entry
        ttk.Label(self.main_frame, text="Structure File:").grid(row=1, column=0, sticky=tk.W, pady=5)
        
        self.file_var = tk.StringVar()
        self.file_entry = ttk.Entry(self.main_frame, textvariable=self.file_var, width=50)
        self.file_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 10), pady=5)
        
        # Browse button
        browse_btn = ttk.Button(self.main_frame, text="Browse", command=self.browse_file)
        browse_btn.grid(row=1, column=2, pady=5)
        
        # View button
        view_btn = ttk.Button(self.main_frame, text="View Structure", 
                             command=self.view_structure, style='Accent.TButton')
        view_btn.grid(row=2, column=0, columnspan=3, pady=20)
        
        # File info
        self.info_text = tk.Text(self.main_frame, height=8, width=60, wrap=tk.WORD)
        self.info_text.grid(row=3, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))
        
        # Scrollbar for info text
        scrollbar = ttk.Scrollbar(self.main_frame, orient=tk.VERTICAL, command=self.info_text.yview)
        scrollbar.grid(row=3, column=3, sticky=(tk.N, tk.S))
        self.info_text.configure(yscrollcommand=scrollbar.set)

    def setup_recent_files(self):
        # Recent files frame
        recent_frame = ttk.LabelFrame(self.main_frame, text="Recent Files", padding="10")
        recent_frame.grid(row=4, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))
        recent_frame.columnconfigure(0, weight=1)
        
        self.recent_listbox = tk.Listbox(recent_frame, height=4)
        self.recent_listbox.grid(row=0, column=0, sticky=(tk.W, tk.E))
        self.recent_listbox.bind('<Double-Button-1>', self.on_recent_file_select)
        
        # Recent files scrollbar
        recent_scrollbar = ttk.Scrollbar(recent_frame, orient=tk.VERTICAL, command=self.recent_listbox.yview)
        recent_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.recent_listbox.configure(yscrollcommand=recent_scrollbar.set)

    def setup_status_bar(self):
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        status_bar = ttk.Label(self.main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))

    def setup_drag_drop(self):
        # Note: Drag and drop requires additional setup on some systems
        # For now, we'll rely on the file browser
        pass

    def browse_file(self):
        filetypes = [
            ('All supported formats', '*.xyz *.cif *.pdb *.vasp *.POSCAR *.CONTCAR *.traj *.json'),
            ('XYZ files', '*.xyz'),
            ('CIF files', '*.cif'),
            ('PDB files', '*.pdb'),
            ('VASP files', '*.vasp *.POSCAR *.CONTCAR'),
            ('Trajectory files', '*.traj'),
            ('JSON files', '*.json'),
            ('All files', '*.*')
        ]
        
        filename = filedialog.askopenfilename(
            title="Select Structure File",
            filetypes=filetypes
        )
        
        if filename:
            self.file_var.set(filename)
            self.analyze_file(filename)

    def on_drop(self, event):
        # Placeholder for drag and drop functionality
        # Would need additional libraries like tkinterdnd2 for proper implementation
        pass

    def analyze_file(self, filename):
        """Analyze the structure file and display information"""
        try:
            self.status_var.set("Analyzing file...")
            self.root.update()
            
            # Read the structure
            atoms = read(filename, index=':')
            
            if len(atoms) == 1:
                atoms = atoms[0]
                num_frames = 1
            else:
                num_frames = len(atoms)
            
            # Get file info
            file_size = os.path.getsize(filename)
            file_size_mb = file_size / (1024 * 1024)
            
            # Display information
            info = f"File: {os.path.basename(filename)}\n"
            info += f"Path: {filename}\n"
            info += f"Size: {file_size_mb:.2f} MB\n"
            info += f"Number of frames: {num_frames}\n"
            
            if num_frames == 1:
                info += f"Number of atoms: {len(atoms)}\n"
                info += f"Cell: {atoms.cell}\n"
                info += f"PBC: {atoms.pbc}\n"
                
                # Get chemical formula
                from ase.formula import Formula
                formula = Formula.from_atoms(atoms)
                info += f"Formula: {formula}\n"
                
                # Get chemical symbols
                symbols = set(atoms.get_chemical_symbols())
                info += f"Elements: {', '.join(sorted(symbols))}\n"
            
            self.info_text.delete(1.0, tk.END)
            self.info_text.insert(1.0, info)
            
            self.status_var.set(f"File loaded: {os.path.basename(filename)}")
            
        except Exception as e:
            self.info_text.delete(1.0, tk.END)
            self.info_text.insert(1.0, f"Error analyzing file:\n{str(e)}")
            self.status_var.set("Error analyzing file")

    def view_structure(self):
        filename = self.file_var.get().strip()
        
        if not filename:
            messagebox.showwarning("No File Selected", "Please select a structure file first.")
            return
        
        if not os.path.exists(filename):
            messagebox.showerror("File Not Found", f"The file '{filename}' does not exist.")
            return
        
        # Add to recent files
        self.add_to_recent_files(filename)
        
        # View in a separate thread to avoid blocking the GUI
        def view_thread():
            try:
                self.status_var.set("Opening structure viewer...")
                atoms = read(filename, index=':')
                
                if len(atoms) == 1:
                    atoms = atoms[0]
                
                view(atoms)
                self.status_var.set("Structure viewer opened")
                
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Error", f"Failed to view structure:\n{str(e)}"))
                self.root.after(0, lambda: self.status_var.set("Error viewing structure"))
        
        thread = threading.Thread(target=view_thread, daemon=True)
        thread.start()

    def add_to_recent_files(self, filename):
        """Add file to recent files list"""
        if filename in self.recent_files:
            self.recent_files.remove(filename)
        
        self.recent_files.insert(0, filename)
        
        # Keep only last 10 files
        self.recent_files = self.recent_files[:10]
        
        self.update_recent_files_display()
        self.save_recent_files()

    def update_recent_files_display(self):
        """Update the recent files listbox"""
        self.recent_listbox.delete(0, tk.END)
        for file in self.recent_files:
            self.recent_listbox.insert(tk.END, os.path.basename(file))

    def on_recent_file_select(self, event):
        """Handle double-click on recent file"""
        selection = self.recent_listbox.curselection()
        if selection:
            index = selection[0]
            if index < len(self.recent_files):
                filename = self.recent_files[index]
                self.file_var.set(filename)
                self.analyze_file(filename)

    def load_recent_files(self):
        """Load recent files from file"""
        try:
            recent_file = Path.home() / ".structure_viewer_recent.txt"
            if recent_file.exists():
                with open(recent_file, 'r') as f:
                    self.recent_files = [line.strip() for line in f.readlines() if line.strip()]
                self.update_recent_files_display()
        except Exception:
            pass

    def save_recent_files(self):
        """Save recent files to file"""
        try:
            recent_file = Path.home() / ".structure_viewer_recent.txt"
            with open(recent_file, 'w') as f:
                for file in self.recent_files:
                    f.write(f"{file}\n")
        except Exception:
            pass

def main():
    # Check if ASE is available
    try:
        import ase
    except ImportError:
        print("Error: ASE (Atomic Simulation Environment) is not installed.")
        print("Please install it using: pip install ase")
        return
    
    # Create the main window
    root = tk.Tk()
    
    # Apply some styling
    style = ttk.Style()
    style.theme_use('clam')
    
    # Create and run the app
    app = StructureViewerApp(root)
    
    # Handle window close
    def on_closing():
        app.save_recent_files()
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    
    # Start the GUI
    root.mainloop()

if __name__ == "__main__":
    main()
