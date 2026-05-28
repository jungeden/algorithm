import heapq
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
    return heap[0]

def generate_codes(node, current_code, codes):
    if node is None: return
    if node.char is not None:
        codes[node.char] = current_code
        return
    generate_codes(node.left, current_code + "0", codes)
    generate_codes(node.right, current_code + "1", codes)

# 정규 허프만 코드 변환 함수
def generate_canonical_codes(codes):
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
    data = "ALGORITHM"
    
    frequencies = defaultdict(int)
    for char in data:
        frequencies[char] += 1

    root = build_huffman_tree(frequencies)
    codes = {}
    generate_codes(root, "", codes)

    # 정규 허프만 코드 생성
    canonical_codes = generate_canonical_codes(codes)
    
    # 비트열 인코딩
    encoded_text = "".join(canonical_codes[char] for char in data)
    
    # --- 압축률 계산 및 출력 ---
    original_bits = len(data) * 8
    compressed_bits = len(encoded_text)
    compression_ratio = (1 - (compressed_bits / original_bits)) * 100

    print("=== [2] 정규 허프만 코딩 압축 결과 ===")
    for char, code in sorted(canonical_codes.items()):
        print(f"'{char}': {code}")
        
    print("-" * 40)
    print(f"원문 데이터   : {data} (총 {len(data)} 글자)")
    print(f"압축 전 크기  : {original_bits} bits")
    print(f"압축 후 크기  : {compressed_bits} bits")
    print(f"실제 압축률   : {compression_ratio:.2f}% 감소")
    print("-" * 40)
