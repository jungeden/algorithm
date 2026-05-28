import heapq
import time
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
    if not codes: return {}
    # 길이 기준 정렬 (길이가 짧은 순, 같으면 알파벳 순)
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

if __name__ == "__main__":
    data = "BEEP BOOP KEEPS" * 2000
    
    # --- 시간 측정 시작 ---
    start_time = time.perf_counter()
    
    # 1. 일반 허프만 코드 생성
    frequencies = defaultdict(int)
    for char in data:
        frequencies[char] += 1
    root = build_huffman_tree(frequencies)
    codes = {}
    generate_codes(root, "", codes)
    
    # 2. 정규 허프만 코드로 변환 및 인코딩
    canonical_codes = generate_canonical_codes(codes)
    encoded_text = "".join(canonical_codes[char] for char in data)
    
    end_time = time.perf_counter()
    # --- 시간 측정 종료 ---
    
    print("=== 정규 허프만 코딩 결과 ===")
    print(f"데이터 길이: {len(data)} 자")
    print(f"순수 수행 시간: {end_time - start_time:.6f} 초")
