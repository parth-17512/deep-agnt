def text_blocks(response):
    content = response.get("content",[])
    ans = []
    for block in content:
        if block.get("type") == "text":
            ans.append(block["text"])
    return ans
