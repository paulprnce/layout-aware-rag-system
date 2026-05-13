import json
with open("data/structured_blocks.json", "r", encoding="utf-8") as f:
    blocks = json.load(f)

chunks = []    
current_text = ""
current_page = None
current_column = None
MAX_CHARS = 900

for block in blocks:

    page = block["page"]
    column = block["column"]
    text = block["text"].strip()

    if not text:
        continue

    if current_page != page or current_column != column:

        if current_text:
            chunks.append({
                "page": current_page,
                "column": current_column,
                "text": current_text.strip()
            })

        current_text = text
        current_page = page
        current_column = column

    else:
        if len(current_text) + len(text) < MAX_CHARS:
            current_text += "\n" + text
        else:
            chunks.append({
                "page": current_page,
                "column": current_column,
                "text": current_text.strip()
            })

            current_text = text

if current_text:
    chunks.append({
        "page": current_page,
        "column": current_column,
        "text": current_text.strip()
    })
with open("data/chunks.json", "w", encoding="utf-8") as f:
            json.dump(chunks, f, indent=4, ensure_ascii=False)        

print(f"Total chunks created: {len(chunks)}")        