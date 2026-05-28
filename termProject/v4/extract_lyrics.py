"""
lyrics.csv → 노래별 .txt 파일 추출기

사용법:
    python extract_lyrics.py                         # 현재 폴더의 lyrics.csv 사용
    python extract_lyrics.py <csv경로>               # CSV 경로 직접 지정
    python extract_lyrics.py <csv경로> <출력폴더>    # 출력 폴더까지 지정

출력:
    001.txt, 002.txt, ... 형식으로 각 노래 가사 저장
    (알파벳과 줄바꿈만 남기고 모든 문장부호·특수문자 제거)
"""

import sys
import os
import re
import pandas as pd


def clean_lyrics(raw: str) -> str:
    """
    가사 문자열 정제:
      1. CSV에 저장된 리터럴 '\\n' 이스케이프를 실제 줄바꿈으로 변환
      2. 알파벳(A-Z, a-z)과 줄바꿈·공백만 남기고 나머지 제거
      3. 각 줄 앞뒤 공백 정리, 빈 줄 제거
    """
    # 리터럴 \n → 실제 줄바꿈
    text = raw.replace("\\n", "\n")

    # 알파벳·공백·줄바꿈만 유지 (숫자·문장부호·특수문자 제거)
    text = re.sub(r"[^A-Za-z \n]", "", text)

    # 줄별로 앞뒤 공백 제거 + 연속 공백 단일화
    lines = [re.sub(r" +", " ", line).strip() for line in text.split("\n")]

    # 빈 줄 제거 후 다시 합치기
    cleaned = "\n".join(line for line in lines if line)
    return cleaned


def main():
    # 인자 처리
    csv_path = sys.argv[1] if len(sys.argv) > 1 else "lyrics.csv"
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "lyrics_output"

    # CSV 존재 확인
    if not os.path.isfile(csv_path):
        print(f"[오류] CSV 파일을 찾을 수 없습니다: {csv_path}")
        sys.exit(1)

    # 출력 폴더 생성
    os.makedirs(output_dir, exist_ok=True)

    # CSV 로드
    print(f"[읽기] {csv_path}")
    df = pd.read_csv(csv_path)

    # 필수 컬럼 확인
    required = {"song_id", "lyrics"}
    if not required.issubset(df.columns):
        print(f"[오류] CSV에 필요한 컬럼이 없습니다. 필요: {required}, 실제: {set(df.columns)}")
        sys.exit(1)

    # song_id 중복 시 첫 번째 행만 사용
    df = df.drop_duplicates(subset="song_id", keep="first")

    success, skipped = 0, 0

    for _, row in df.iterrows():
        song_id = int(row["song_id"])
        raw_lyrics = str(row["lyrics"]) if pd.notna(row["lyrics"]) else ""

        if not raw_lyrics.strip():
            print(f"  [건너뜀] song_id={song_id}: 가사 없음")
            skipped += 1
            continue

        cleaned = clean_lyrics(raw_lyrics)

        if not cleaned.strip():
            print(f"  [건너뜀] song_id={song_id}: 정제 후 내용 없음")
            skipped += 1
            continue

        # 파일명: 003자리 zero-padding (최대 song_id 자릿수에 맞춤)
        digits = max(3, len(str(df["song_id"].max())))
        filename = f"{str(song_id).zfill(digits)}.txt"
        filepath = os.path.join(output_dir, filename)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(cleaned)

        success += 1

    print(f"\n[완료] 총 {success}개 파일 저장 → '{output_dir}/' 폴더")
    if skipped:
        print(f"       건너뜀: {skipped}개 (가사 없음 또는 정제 후 빈 파일)")


if __name__ == "__main__":
    main()
