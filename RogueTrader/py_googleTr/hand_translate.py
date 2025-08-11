from json import loads
import json
from requests import get
import os

# 현재 스크립트 파일의 디렉토리
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# 상위 디렉터리로 이동
BASE_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))

# 파일 경로 설정 (상위 폴더/lang/origin/)
work_path = os.path.join(BASE_DIR, "lang", "output", "missing_uuids.jsonn")
output_path = os.path.join(BASE_DIR, "lang", "output", "")

data = "사이버 이글이 {g|f:ec56854df2e84ef196a49079a43b5211}날아오를{/g} 때, 적이 {g|f:90f1c90ae52342fda66f67d43e988286}미끼{/g} 효과가 걸린 아군을 공격하면, 이 효과의 각 중첩마다 사이버 이글이 자신의 무기 {g|Encyclopedia:DamageGlossary}피해{/g}를 공격자에게 입힐 수 있다. 효과가 발동되면, 아군은 이 효과의 중첩을 −1 잃는다."


# api 작업
output = {"strings": {}}
text = data.split('\n')
translated_lines = []

# 줄바꿈이 있는 경우 하나씩 요청 처리
if '\n' in data:
    for line in text:
        params = {
            "client": "gtx",
            "dt": "t",
            "sl": "en",
            "tl": "ko",
            "q": line
        }
        response = get("https://translate.googleapis.com/translate_a/single", params=params)
        translated = loads(response.text)[0][0][0]
        translated_lines.append(translated)
    # 처리 완료 건 합치기
    translated_text = '\n'.join(translated_lines)
else:
    params = {
        "client": "gtx",
        "dt": "t",
        "sl": "en",
        "tl": "ko",
        "q": text
    }
    response = get("https://translate.googleapis.com/translate_a/single", params=params)
    translated_text = loads(response.text)[0][0][0]

# 특정 단어 교체
if "도적 상인" in translated_text:
    translated_text = translated_text.replace("도적 상인", "로그 트레이더")

if "항목" in translated_text:
    translated_text = translated_text.replace("항목", "아이템")

if "외상" in translated_text:
    translated_text = translated_text.replace("외상", "트라우마")

if "공극" in translated_text:
    translated_text = translated_text.replace("공극", "voidship")

print(translated_text)