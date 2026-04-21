async def make_chunks(content: str, max_length: int):
    split_content = content.splitlines()

    chunks = []
    current_chunk = ""

    for line in split_content:
        if len(current_chunk) + len(line) > max_length:
            chunks.append(current_chunk[:current_chunk.rfind("\n")])
            current_chunk = ""
            current_chunk += line + "\n"
        else:
            current_chunk += line + "\n"
    
    if current_chunk:
        chunks.append(current_chunk[:current_chunk.rfind("\n")])

    return chunks