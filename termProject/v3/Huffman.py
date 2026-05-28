import heapq
from collections import defaultdict

# 1. 허프만 트리 노드 클래스
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

# 2. 허프만 트리 생성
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

# 3. 일반 허프만 코드 생성
def generate_codes(node, current_code, codes):
    if node is None:
        return
    if node.char is not None:
        codes[node.char] = current_code
        return
    generate_codes(node.left, current_code + "0", codes)
    generate_codes(node.right, current_code + "1", codes)

if __name__ == "__main__":
    # 테스트 입력 데이터
    data = "ALGORITHM"
    
    # 빈도수 계산
    frequencies = defaultdict(int)
    for char in data:
        frequencies[char] += 1

    # 트리 및 일반 코드 생성
    root = build_huffman_tree(frequencies)
    codes = {}
    generate_codes(root, "", codes)

    # 비트열 인코딩
    encoded_text = "".join(codes[char] for char in data)
    
    # --- 압축률 계산 및 출력 ---
    original_bits = len(data) * 8  # 일반 텍스트는 문자당 8비트(1바이트) 가정
    compressed_bits = len(encoded_text)
    compression_ratio = (1 - (compressed_bits / original_bits)) * 100

    print("=== [1] 일반 허프만 코딩 압축 결과 ===")
    for char, code in sorted(codes.items()):
        print(f"'{char}': {code}")
        
    print("-" * 40)
    print(f"원문 데이터   : {data} (총 {len(data)} 글자)")
    print(f"압축 전 크기  : {original_bits} bits")
    print(f"압축 후 크기  : {compressed_bits} bits")
    print(f"실제 압축률   : {compression_ratio:.2f}% 감소")
    print("-" * 40)
