#!/usr/bin/env python3
"""
File Processing Program
Asks user for filename, reads file, counts words, converts to uppercase, and writes to output.txt
Includes comprehensive error handling for file operations
"""

import os

def get_filename_from_user():
    """
    Prompts user for filename with input validation
    Returns the filename entered by the user
    """
    while True:
        filename = input("📁 Please enter the filename to process: ").strip()
        if filename:
            return filename
        else:
            print("❌ Error: Filename cannot be empty. Please try again.")

def process_file():
    """
    Main function to process the user-specified file and create output file
    Includes comprehensive error handling for various file operation scenarios
    """
    # Get filename from user
    filename = get_filename_from_user()
    
    try:
        # Check if file exists before attempting to open
        if not os.path.exists(filename):
            print(f"❌ Error: File '{filename}' does not exist!")
            print("💡 Please check the filename and try again.")
            return
        
        # Check if it's actually a file (not a directory)
        if not os.path.isfile(filename):
            print(f"❌ Error: '{filename}' is not a valid file!")
            return
        
        # Check file permissions before reading
        if not os.access(filename, os.R_OK):
            print(f"❌ Error: Permission denied! Cannot read file '{filename}'")
            print("💡 Please check file permissions.")
            return
        
        # Read the contents of the specified file
        try:
            with open(filename, 'r', encoding='utf-8') as input_file:
                content = input_file.read()
        except UnicodeDecodeError:
            print(f"❌ Error: Cannot decode file '{filename}' with UTF-8 encoding!")
            print("💡 The file might be a binary file or use a different encoding.")
            return
        except PermissionError:
            print(f"❌ Error: Permission denied while reading '{filename}'!")
            return
        
        # Check if file is empty
        if not content.strip():
            print(f"⚠️  Warning: File '{filename}' is empty!")
            print("📝 Processing empty file...")
        
        # Count the number of words in the file
        words = content.split()
        word_count = len(words)
        
        # Convert all text to uppercase
        uppercase_content = content.upper()
        
        # Prepare the output content
        output_content = f"PROCESSED TEXT FROM '{filename}':\n{uppercase_content}\n\nWORD COUNT: {word_count} words"
        
        # Create output filename
        output_filename = 'output.txt'
        
        # Write the processed text and word count to output.txt
        try:
            with open(output_filename, 'w', encoding='utf-8') as output_file:
                output_file.write(output_content)
        except PermissionError:
            print(f"❌ Error: Permission denied! Cannot write to '{output_filename}'")
            print("💡 Please check if the file is open in another program or check folder permissions.")
            return
        except OSError as e:
            print(f"❌ Error: Cannot write to '{output_filename}': {e}")
            return
        
        # Print success message
        print(f"✅ Success! File processing completed.")
        print(f"📂 Input file: '{filename}'")
        print(f"📊 Total words processed: {word_count}")
        print(f"📁 Results saved to '{output_filename}'")
        
    except FileNotFoundError:
        print(f"❌ Error: File '{filename}' not found!")
        print("💡 Please check the filename and path.")
    except IsADirectoryError:
        print(f"❌ Error: '{filename}' is a directory, not a file!")
    except PermissionError:
        print(f"❌ Error: Permission denied accessing '{filename}'!")
    except OSError as e:
        print(f"❌ Error: Operating system error occurred: {e}")
    except Exception as e:
        print(f"❌ Unexpected error occurred: {e}")
        print("💡 Please try again or contact support if the problem persists.")

def run_file_processor():
    """
    Interactive function to run the file processor with retry option
    """
    print("🔥 File Processing Program with Error Handling 🔥")
    print("=" * 50)
    
    while True:
        process_file()
        
        # Ask user if they want to process another file
        while True:
            retry = input("\n🔄 Would you like to process another file? (y/n): ").strip().lower()
            if retry in ['y', 'yes']:
                print("\n" + "=" * 50)
                break
            elif retry in ['n', 'no']:
                print("👋 Thank you for using File Processor! Goodbye!")
                return
            else:
                print("❌ Please enter 'y' for yes or 'n' for no.")

if __name__ == "__main__":
    run_file_processor()
