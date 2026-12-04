def text_blocks(response):
    content = response.get("content",[])
    ans = []
    for block in content:
        if block.get("type") == "text":
            ans.append(block["text"])
    return ans


def text_of(response):
    txt = text_blocks(response)
    return "\n".join(txt).strip()


def tool_uses(response):
    content = response.get("content",[])
    matches = []
    for block in content:
        if block.get("type") == "tool_use":
            matches.append(block)
    return matches
