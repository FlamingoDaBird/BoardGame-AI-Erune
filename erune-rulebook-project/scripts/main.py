import re

def process_erune_text(input_file, output_file):
    \"\"\"
    Processes the Erune rulebook text, extracts headings and page numbers,
    and writes them to an output Markdown file.
    \"\"\"
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Error: Input file not found: {input_file}")
        return

    # Use regex to find lines starting with a number (likely page numbers)
    matches = re.findall(r"^[0-9]+.*", text, re.MULTILINE)

    with open(output_file, 'w', encoding='utf-8') as outfile:
        for match in matches:
            outfile.write(match + "\n")

if __name__ == "__main__":
    input_file = "/home/flamingo/Repos/Erune-MoS-AI/Erune-Rulebook.md"
    output_file = "erune-rulebook-project/output/erune-rulebook.md"
    process_erune_text(input_file, output_file)
    print(f"Processed {input_file} and saved to {output_file}")<important_rules> You are in agent mode. If you need to use multiple tools, you can call multiple read-onl