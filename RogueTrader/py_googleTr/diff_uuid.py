import json
import os
# # 파일 경로
# file1_path = "./../lang/origin/enGB.origin.json"
# file2_path = "../lang/origin/enGB.ko.withEng.json"

# 현재 스크립트 파일의 디렉토리
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# 상위 디렉터리로 이동
BASE_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))

# 파일 경로 설정 (상위 폴더/lang/origin/)
file1_path = os.path.join(BASE_DIR, "lang", "origin", "enGB.origin.json")
file2_path = os.path.join(BASE_DIR, "lang", "origin", "enGB_onlyEng.json")
output_path = os.path.join(BASE_DIR, "lang", "output", "missing_uuids.json")

# 파일 읽기
with open(file1_path, "r", encoding="utf-8") as f1:
    data1 = json.load(f1)

with open(file2_path, "r", encoding="utf-8") as f2:
    data2 = json.load(f2)

# uuid 추출
uuids1 = set(data1["strings"].keys())
uuids2 = set(data2["strings"].keys())

# file1에는 있지만 file2에는 없는 uuid
missing_uuids = uuids1 - uuids2

# 없는 uuid만 저장할 dict 만들기
missing_data = {"strings": {}}

for i, uuid in enumerate(missing_uuids, start=1):
    missing_data["strings"][uuid] = data1["strings"][uuid]
    
    # 1000번째마다 진행 상황 출력
    if i % 1000 == 0:
        print(f"{i} / {len(missing_uuids)} 처리 완료...")

# 저장
with open(output_path, "w", encoding="utf-8") as out:
    json.dump(missing_data, out, ensure_ascii=False, indent=4)

print(f"총 {len(missing_uuids)}개의 UUID가 file2에 없음. '{output_path}'에 저장 완료.")