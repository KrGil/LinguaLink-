import json
from json import loads
import re

def remove_spaces_in_braces(text):
    # 중괄호 {} 안의 내용을 찾아서 처리
    def replacer(match):
        content = match.group(1)
        # |, : 앞뒤 공백 제거 및 전체 공백 제거
        # 1) | 와 : 앞뒤 공백 제거
        content = re.sub(r'\s*\|\s*', '|', content)
        content = re.sub(r'\s*:\s*', ':', content)
        # 2) 나머지 공백도 모두 제거
        content = content.replace(' ', '')
        return '{' + content + '}'

    # 중괄호 안 내용만 처리
    return re.sub(r'\{([^{}]+)\}', replacer, text)

import_path = 'after_sum_enGB_onlyEng.json'
output_path='after_sum_enGB_onlyEng_test.json'
with open(import_path, "r", encoding="utf-8") as f1:
    output_data = json.load(f1)

output = output_data
for uuid, val in output_data['strings'].items():
    print(val.get("Text") or val.get("text") or "")
    text = val.get("Text") or val.get("text") or ""
    print(f"Processing UUID: {uuid} with text: {text[:30]}...")
    worked_text = remove_spaces_in_braces(text)
    # print(f"{uuid}: {text} => {worked_text}")

    output["strings"][uuid] = {
        "Offset": val.get("Offset", 0),
        "Text": worked_text
    }

with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(output, f, indent=4, ensure_ascii=False)
