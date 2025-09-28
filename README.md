# URL Text Formatter

A Python script that converts markdown files containing URLs and text into formatted numbered lists with proper markdown link syntax.

## Features

- GUI file selection dialog for easy file picking
- Automatically processes markdown files (`.md`)
- Extracts URLs and associated text from each line
- Formats them as numbered markdown links
- Saves output to a new file with `_edit` suffix

## Requirements

- Python 3.x
- tkinter (usually included with Python)

## Usage

1. Run the script:
   ```bash
   python url_text_formatter.py
   ```

2. A file dialog will open - select your markdown file

3. The script will process the file and create a new file with `_edit.md` suffix

## Input Format

The script expects lines containing URLs and text, for example:
```
Check out this website https://example.com for more info
Another useful resource https://github.com about coding
```

## Output Format

The script converts the input to numbered markdown links:
```
1. [Check out this website for more info](https://example.com)
2. [Another useful resource about coding](https://github.com)
```

## How It Works

1. Uses tkinter file dialog for file selection
2. Reads the input markdown file line by line
3. Uses regex pattern `https?://\S+` to find URLs
4. Extracts the URL and remaining text from each line
5. Formats as numbered markdown links: `1. [text](url)`
6. Saves to new file with `_edit.md` suffix

## File Structure

- `url_text_formatter.py` - Main script file
- Input: Any markdown file with URLs and text
- Output: `{filename}_edit.md` with formatted links