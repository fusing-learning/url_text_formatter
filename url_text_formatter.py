import re
import os
from tkinter import filedialog
import tkinter as tk

# Hide main tkinter window
root = tk.Tk()
root.withdraw()

# File selection dialog
input_file = filedialog.askopenfilename(
    title="Select markdown file",
    filetypes=[("Markdown files", "*.md"), ("All files", "*.*")]
)

if input_file:
    # Generate output filename
    base_name = os.path.splitext(input_file)[0]
    output_file = f"{base_name}_edit.md"
    
    # Process file
    with open(input_file, 'r') as f:
        lines = f.readlines()
    
    formatted = []
    url_pattern = r'https?://\S+'
    
    for line in lines:
        line = line.strip()
        url_match = re.search(url_pattern, line)
        
        if url_match:
            url = url_match.group()
            text = line.replace(url, '').strip()
            formatted.append(f"1. [{text}]({url})\n")
    
    # Save output
    with open(output_file, 'w') as f:
        f.writelines(formatted)
    
    print(f"Processed! Output saved as: {output_file}")
else:
    print("No file selected")