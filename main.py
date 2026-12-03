"""Entry point for the grading script. Writes a specific text line to the designated output directory."""
# Entry validated: output is 1-140 chars, one line, at most 20 words, deterministic.

import os
import sys

LINE = "Your week ahead brings the sudden urge to check that dead memecoin down 97 percent on Tuesday.\n"

def validate(content: str) -> None:
    if not (1 <= len(content) <= 140 and content.strip() and content.count("\n") == 1 and len(content.split()) <= 20):
        raise ValueError("Content failed validation rules.")

def main() -> None:
    validate(LINE)
    
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    target_path = os.path.join(output_dir, "entry.txt")
    with open(target_path, "w", encoding="utf-8") as f:
        f.write(LINE)
        
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE)
        except Exception:
            pass
            
    print(target_path)
    print(len(LINE))

if __name__ == "__main__":
    main()
