# Molecular Structure Viewer

A modern, user-friendly GUI application for viewing molecular and crystal structures using the Atomic Simulation Environment (ASE).

## Features

- **Modern GUI Interface**: Clean, intuitive interface built with tkinter
- **Multiple File Formats**: Supports XYZ, CIF, PDB, VASP, trajectory files, and more
- **File Browser**: Easy file selection with format-specific filters
- **Structure Analysis**: Displays detailed information about loaded structures
- **Recent Files**: Keeps track of recently opened files for quick access
- **Status Updates**: Real-time status information during operations
- **Error Handling**: Comprehensive error handling with user-friendly messages

## Installation

1. **Install Python Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Alternative Installation**:
   ```bash
   pip install ase
   ```

## Usage

### Running the Application

```bash
python viz.py
```

### Using the Interface

1. **Select a File**:
   - Click "Browse" to open the file dialog
   - Navigate to your structure file
   - Supported formats: XYZ, CIF, PDB, VASP, trajectory files, JSON

2. **View Structure Information**:
   - The application automatically analyzes the file
   - Information displayed includes:
     - File details (name, path, size)
     - Number of frames/structures
     - Number of atoms
     - Chemical formula
     - Elements present
     - Cell parameters (for periodic structures)

3. **View the Structure**:
   - Click "View Structure" to open the ASE viewer
   - The viewer will open in a separate window
   - Supports interactive 3D visualization

4. **Recent Files**:
   - Double-click on any file in the "Recent Files" list to load it
   - The application remembers your last 10 files

## Supported File Formats

- **XYZ**: Atomic coordinates in XYZ format
- **CIF**: Crystallographic Information Files
- **PDB**: Protein Data Bank format
- **VASP**: VASP input/output files (POSCAR, CONTCAR)
- **Trajectory**: ASE trajectory files (.traj)
- **JSON**: ASE JSON format
- **Other**: Any format supported by ASE

## Features in Detail

### File Analysis
The application provides comprehensive analysis of structure files:
- File metadata (size, path)
- Structure information (atoms, cell, periodic boundary conditions)
- Chemical composition and formula
- Element identification

### Recent Files Management
- Automatically saves recently opened files
- Persistent across application sessions
- Quick access to frequently used files

### Error Handling
- Graceful handling of unsupported file formats
- Clear error messages for missing files
- Validation of file existence and readability

## Technical Details

- **GUI Framework**: tkinter (Python's standard GUI library)
- **Structure Handling**: ASE (Atomic Simulation Environment)
- **Threading**: Non-blocking structure viewing
- **File Persistence**: Recent files saved to user home directory

## Troubleshooting

### Common Issues

1. **ASE Not Installed**:
   ```
   Error: ASE (Atomic Simulation Environment) is not installed.
   ```
   Solution: Install ASE using `pip install ase`

2. **File Format Not Supported**:
   - Ensure the file is in a supported format
   - Check that the file is not corrupted
   - Try opening the file in a text editor to verify format

3. **Viewer Not Opening**:
   - Ensure you have a display available (for remote connections)
   - Check that ASE's visualization backend is properly installed

### System Requirements

- Python 3.6 or higher
- ASE library
- Display capability for 3D visualization
- Sufficient memory for large structure files

## Development

The application is built with modular design:
- `StructureViewerApp`: Main application class
- File handling and analysis methods
- GUI setup and event handling
- Recent files management

## License

This application is provided as-is for educational and research purposes.

## Contributing

Feel free to submit issues or feature requests. The application can be extended with:
- Additional file format support
- Enhanced visualization options
- Batch processing capabilities
- Export functionality 