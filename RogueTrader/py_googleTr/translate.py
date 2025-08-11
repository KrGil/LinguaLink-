import json
import os
import time
from json import loads
from requests import get, exceptions

def translate_json_texts(work_path, output_path):
    # 함수 호출 예시
    # 현재 스크립트 파일의 디렉토리
    SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

    # 상위 디렉터리로 이동
    BASE_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))

    # 파일 경로 설정 (상위 폴더/lang/origin/)
    work_path = os.path.join(BASE_DIR, "lang", "output", work_path)
    output_path = os.path.join(BASE_DIR, "lang", "output", output_path)


    # 1. 진행중인 output 파일이 있다면 읽기, 아니면 work_path 데이터 로드
    if os.path.exists(output_path):
        with open(output_path, "r", encoding="utf-8") as f1:
            output_data = json.load(f1)
        with open(work_path, "r", encoding="utf-8") as f2:
            work_data = json.load(f2)
        uuid1 = set(work_data["strings"].keys())
        uuid2 = set(output_data["strings"].keys())
        missing_uuids = uuid1 - uuid2
        total = len(missing_uuids)
        print(f"추가할 UUID 수: {total}".encode('cp949', errors='ignore').decode('cp949'))
        data = {"strings": {}}
        for i, uuid in enumerate(missing_uuids, start=1):
            data["strings"][uuid] = work_data["strings"][uuid]
        output = output_data
    else:
        with open(work_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        output = {"strings": {}}

    # 2. api 작업

    i = 0
    for uuid, val in data['strings'].items():
        i += 1

        while True:
            try:
                # 진행상황 출력
                if i % 100 == 0:
                    print(f"{i} Processed {uuid} strings... {val.get('Text', '')[:30]}...".encode('cp949', errors='ignore').decode('cp949'))

                text = val.get("Text", "").split('\n')
                translated_lines = []

                if '\n' in val.get("Text", ""):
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
                    translated_text = '\n'.join(translated_lines)
                else:
                    params = {
                        "client": "gtx",
                        "dt": "t",
                        "sl": "en",
                        "tl": "ko",
                        "q": val.get("Text", "")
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

                output["strings"][uuid] = {
                    "Offset": val.get("Offset", 0),
                    "Text": translated_text
                }

                if i % 10 == 0:
                    print(f"{i} Processed {uuid} strings... {val.get('Text', '')[:30]}...".encode('cp949', errors='ignore').decode('cp949'))
                    with open(output_path, 'w', encoding='utf-8') as f:
                        json.dump(output, f, indent=4, ensure_ascii=False)
                    print(f"{i} / {total} 누적 저장 완료")

                break  # 성공하면 while문 탈출

            except (exceptions.RequestException, json.JSONDecodeError) as e:
                print(f"에러 발생: {e} - 30초 후 재시도 합니다...".encode('cp949', errors='ignore').decode('cp949'))
                time.sleep(30)

    # 마지막 저장
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=4, ensure_ascii=False)
    remainder = len(data) % 10
    if remainder != 0:
        print(f"마지막 {remainder}개 저장 완료".encode('cp949', errors='ignore').decode('cp949'))


translate_json_texts('missing_uuids.json', 'output.json')