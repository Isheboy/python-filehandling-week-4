# 🔥 File Processor with Error Handling

A robust Python file processing program that demonstrates comprehensive error handling techniques. This program reads text files, processes them (word count and uppercase conversion), and writes the results to an output file.

## 📋 Features

- **Interactive filename input** - User can specify any file to process
- **Comprehensive error handling** - Handles various file operation errors gracefully
- **Word counting** - Counts total words in the input file
- **Text transformation** - Converts all text to uppercase
- **Output generation** - Creates a processed output file
- **Multi-file processing** - Option to process multiple files in one session

## 🛡️ Error Handling Lab Implementation

This program implements robust error handling for the following scenarios:

### File-Related Errors

- ❌ **File Not Found** - When the specified file doesn't exist
- ❌ **Permission Denied** - When the file can't be read due to permissions
- ❌ **Directory Error** - When the path points to a directory instead of a file
- ❌ **Encoding Issues** - When the file can't be decoded with UTF-8
- ❌ **Write Permissions** - When the output file can't be created/written

### Input Validation

- ❌ **Empty Filename** - Prevents processing with empty filename input
- ⚠️ **Empty Files** - Handles empty files with appropriate warnings

### System-Level Errors

- ❌ **Operating System Errors** - General OS-level file operation issues
- ❌ **Unexpected Errors** - Catch-all for unforeseen exceptions

## 🚀 Usage

1. **Run the program:**

   ```bash
   python file_processor.py
   ```

2. **Enter filename when prompted:**

   ```
   📁 Please enter the filename to process: input.txt
   ```

3. **View results:**
   - The program will process the file and display statistics
   - Results are saved to `output.txt`
   - Option to process additional files

## 📂 File Structure

```
python-filehandling-week-4/
├── file_processor.py    # Main program with error handling
├── input.txt           # Sample input file
├── output.txt          # Generated output file (after running)
└── README.md           # This documentation
```

## 💡 Example Usage

### Successful Processing

```
🔥 File Processing Program with Error Handling 🔥
==================================================
📁 Please enter the filename to process: input.txt
✅ Success! File processing completed.
📂 Input file: 'input.txt'
📊 Total words processed: 25
📁 Results saved to 'output.txt'

🔄 Would you like to process another file? (y/n): n
👋 Thank you for using File Processor! Goodbye!
```

### Error Handling Examples

```
📁 Please enter the filename to process: nonexistent.txt
❌ Error: File 'nonexistent.txt' does not exist!
💡 Please check the filename and try again.
```

```
📁 Please enter the filename to process: /restricted/file.txt
❌ Error: Permission denied! Cannot read file '/restricted/file.txt'
💡 Please check file permissions.
```

## 🔧 Technical Details

### Dependencies

- **Python 3.6+** (uses f-strings)
- **Built-in modules only** (`os` module for file operations)

### Error Handling Strategy

The program uses a layered approach to error handling:

1. **Pre-validation** - Check file existence and permissions before opening
2. **Specific Exception Handling** - Catch specific error types with targeted messages
3. **Graceful Degradation** - Continue operation when possible (e.g., empty files)
4. **User Feedback** - Provide clear, actionable error messages

### Code Structure

- `get_filename_from_user()` - Handles user input with validation
- `process_file()` - Main processing logic with comprehensive error handling
- `run_file_processor()` - Interactive wrapper with retry functionality

## 🎯 Learning Objectives Achieved

This project demonstrates:

- ✅ **Exception Handling** - Multiple try-catch blocks for different error scenarios
- ✅ **File Operations** - Safe file reading and writing with proper resource management
- ✅ **Input Validation** - User input sanitization and validation
- ✅ **Error Recovery** - Graceful handling of errors without program crashes
- ✅ **User Experience** - Clear feedback and guidance for error resolution

## 🚨 Error Types Handled

| Error Type           | Description         | User Impact                      |
| -------------------- | ------------------- | -------------------------------- |
| `FileNotFoundError`  | File doesn't exist  | Clear message with suggestion    |
| `PermissionError`    | Access denied       | Permission guidance provided     |
| `IsADirectoryError`  | Path is directory   | Specific directory error message |
| `UnicodeDecodeError` | Encoding issues     | Binary file detection            |
| `OSError`            | System-level errors | General OS error handling        |
| `Exception`          | Unexpected errors   | Fallback error handling          |

## 🎉 Sample Output File

After processing, `output.txt` will contain:

```
PROCESSED TEXT FROM 'input.txt':
[UPPERCASE VERSION OF INPUT TEXT]

WORD COUNT: [NUMBER] words
```

## 🔄 Future Enhancements

Potential improvements for this error handling lab:

- Support for different text encodings
- Batch file processing
- Configuration file for output settings
- Logging of errors to file
- Progress indicators for large files

---

**Created for PLP Academy - Python Module Week 4**  
**Assignment 4:File Read and Write Challenge 🖋️ and Error Handling Lab 🧪**
