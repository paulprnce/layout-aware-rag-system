import fitz
import json
doc = fitz.open("data/REFERNCE_PDF.pdf")
seen_blocks = set()
all_blocks = []
for page_num in range(len(doc)):

    page = doc[page_num]

    blocks = page.get_text("blocks")

    print(f"\nTOTAL BLOCKS ON PAGE {page_num+1}: {len(blocks)}")
    processed_blocks = []
    for block in blocks:

        x0 = block[0]
        y0 = block[1]
        text = block[4]

        if x0 < 250:
            column = "LEFT"
        else:
            column = "RIGHT"

        block_id = (x0, y0, text)
        if block_id not in seen_blocks:
                seen_blocks.add(block_id)
                processed_blocks.append({
                    "page": page_num + 1,
                    "x": x0,
                    "y": y0,
                    "column": column,
                    "text": text
                })
    processed_blocks.sort(
                        key=lambda b: (
                            0 if b["column"] == "LEFT" else 1,
                            b["y"])) 
                
    all_blocks.extend(processed_blocks) 

    for block in processed_blocks:

            print("\n------------------")
            print(f"Column: {block['column']}")
            print(f"Y Position: {block['y']}")
            print(f"Text Preview: {block['text'][:100]}")

with open("data/structured_blocks.json", "w", encoding="utf-8") as f:
    json.dump(all_blocks, f, indent=4, ensure_ascii=False)