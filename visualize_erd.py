import os
import subprocess
import re

def generate_png_from_mermaid(md_file="schema_erd.md", output_png="schema_erd.png"):
    if not os.path.exists(md_file):
        print(f"Error: Markdown file '{md_file}' not found.")
        return

    try:
        with open(md_file, "r") as f:
            content = f.read()

        # Extract Mermaid code block
        match = re.search(r"```mermaid\n(.*?)\n```", content, re.DOTALL)
        if not match:
            print("Error: Could not find Mermaid code block in the markdown file.")
            return

        mermaid_code = match.group(1)

        # Create a temporary file for the mermaid code
        temp_mmd = "temp_schema.mmd"
        with open(temp_mmd, "w") as f:
            f.write(mermaid_code)

        print("Generating PNG image locally via Mermaid CLI (mmdc)...")
        
        # Robust path detection for mmdc
        mmdc_command = "mmdc"
        # Common Windows paths if not in PATH
        user_npm_path = os.path.expandvars(r"%APPDATA%\npm\mmdc.cmd")
        if not subprocess.run(["where", "mmdc"], capture_output=True, shell=True).returncode == 0:
            if os.path.exists(user_npm_path):
                mmdc_command = user_npm_path
                print(f"Using mmdc from: {mmdc_command}")

        # Call mmdc locally
        try:
            result = subprocess.run(
                [mmdc_command, "-i", temp_mmd, "-o", output_png],
                capture_output=True,
                text=True,
                check=True,
                shell=True
            )
            print(f"Successfully saved ER diagram image to {output_png}")
        except subprocess.CalledProcessError as e:
            print(f"Error: Mermaid CLI failed with error code {e.returncode}")
            print(f"Stdout: {e.stdout}")
            print(f"Stderr: {e.stderr}")
        finally:
            # Clean up temp file
            if os.path.exists(temp_mmd):
                os.remove(temp_mmd)
            
    except Exception as e:
        print(f"Error during image generation: {e}")

if __name__ == "__main__":
    generate_png_from_mermaid()
