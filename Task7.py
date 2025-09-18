def analyze_file():
    while True:
        try:
            # Ask user for filename
            filename = input("Enter filename: ")
            
            # Try to open file
            with open(filename, "r", encoding="utf-8") as file:
                content = file.read()
            
            # Count lines, words, characters
            num_lines = content.count("\n") + 1 if content else 0
            num_words = len(content.split())
            num_chars = len(content)
            
            # Show results
            print("\nFile Analysis Results:")
            print(f"Lines: {num_lines}")
            print(f"Words: {num_words}")
            print(f"Characters: {num_chars}")
            
            break  # Exit loop once successful
        
        except FileNotFoundError:
            print("❌ File not found. Please try again.\n")

# ---- Run Program ----
analyze_file()
