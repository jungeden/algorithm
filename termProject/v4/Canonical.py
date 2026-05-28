import heapq
import sys
import os
import time
import pickle
from collections import defaultdict


class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_tree(frequencies):
    heap = [Node(char, freq) for char, freq in frequencies.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(heap, merged)
    return heap[0] if heap else None


def generate_codes(node, current_code, codes):
    if node is None:
        return
    if node.char is not None:
        codes[node.char] = current_code
        return
    generate_codes(node.left, current_code + "0", codes)
    generate_codes(node.right, current_code + "1", codes)


def generate_canonical_codes(codes):
    if not codes:
        return {}
    # 길이 기준 정렬 (길이 짧은 순 → 알파벳 순)
    sorted_chars = sorted(codes.keys(), key=lambda x: (len(codes[x]), x))

    canonical_codes = {}
    current_code = 0
    current_length = len(codes[sorted_chars[0]])

    for char in sorted_chars:
        code_len = len(codes[char])
        while current_length < code_len:
            current_code <<= 1
            current_length += 1
        canonical_codes[char] = bin(current_code)[2:].zfill(code_len)
        current_code += 1

    return canonical_codes


def bits_to_bytes(bit_string):
    """비트 문자열을 바이트로 변환 (패딩 포함)"""
    padding = (8 - len(bit_string) % 8) % 8
    bit_string += "0" * padding
    byte_array = bytearray()
    for i in range(0, len(bit_string), 8):
        byte_array.append(int(bit_string[i:i+8], 2))
    return bytes(byte_array), padding


def compress_file(input_path):
    """단일 파일을 정규(캐노니컬) 허프만으로 압축"""
    with open(input_path, "r", encoding="utf-8") as f:
        data = f.read()

    if not data:
        print(f"  [경고] '{input_path}' 파일이 비어 있습니다.")
        return

    original_size_bytes = os.path.getsize(input_path)

    # --- 시간 측정 시작 ---
    start_time = time.perf_counter()

    # 1. 일반 허프만 코드 생성
    frequencies = defaultdict(int)
    for char in data:
        frequencies[char] += 1
    root = build_huffman_tree(frequencies)
    codes = {}
    generate_codes(root, "", codes)

    # 2. 정규(캐노니컬) 허프만 코드로 변환 및 인코딩
    canonical_codes = generate_canonical_codes(codes)
    encoded_bits = "".join(canonical_codes[char] for char in data)

    end_time = time.perf_counter()
    # --- 시간 측정 종료 ---

    compressed_bytes, padding = bits_to_bytes(encoded_bits)

    # 출력 파일 저장
    base_name = os.path.splitext(os.path.basename(input_path))[0]
    output_path = f"CanonicalHuffman/{base_name}_CH.bin"
    with open(output_path, "wb") as f:
        # 헤더: 패딩(1바이트) + 코드 테이블 크기(4바이트) + 코드 테이블 + 압축 데이터
        table_bytes = pickle.dumps(canonical_codes)
        table_len = len(table_bytes).to_bytes(4, "big")
        f.write(bytes([padding]))
        f.write(table_len)
        f.write(table_bytes)
        f.write(compressed_bytes)

    actual_output_size = os.path.getsize(output_path)

    print(f"\n  [파일] {os.path.basename(input_path)}")
    print(f"  {'원본 크기':<15}: {original_size_bytes:>10,} bytes")
    print(f"  {'압축 크기(헤더포함)':<15}: {actual_output_size:>10,} bytes")
    print(f"  {'압축률':<15}: {actual_output_size / original_size_bytes * 100:>9.2f}%  "
          f"({'%.2f' % (100 - actual_output_size / original_size_bytes * 100)}% 절감)")
    print(f"  {'인코딩 시간':<15}: {end_time - start_time:>9.6f} 초")
    print(f"  {'저장 경로':<15}: {output_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("사용법: python Canonical.py <파일1> [파일2] ...")
        print("예시:  python Canonical.py sample.txt data.txt")
        sys.exit(1)

    print("=" * 55)
    print("         정규 허프만 코딩 압축")
    print("=" * 55)

    for input_path in sys.argv[1:]:
        if not os.path.isfile(input_path):
            print(f"\n  [오류] '{input_path}' 파일을 찾을 수 없습니다.")
            continue
        compress_file(input_path)

    print("\n" + "=" * 55)
    print("압축 완료.")
