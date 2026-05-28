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

# 4. 정규 허프만 코드(Canonical Code) 변환
def generate_canonical_codes(codes):
    # 길이 기준 정렬 (길이가 짧은 순, 같으면 알파벳 순)
    sorted_chars = sorted(codes.keys(), key=lambda x: (len(codes[x]), x))
    
    canonical_codes = {}
    current_code = 0
    current_length = len(codes[sorted_chars[0]])

    for char in sorted_chars:
        code_len = len(codes[char])
        
        # 길이가 길어지면 비트를 왼쪽으로 시프트(Shift)하고 0으로 채움
        while current_length < code_len:
            current_code <<= 1
            current_length += 1
        
        canonical_codes[char] = bin(current_code)[2:].zfill(code_len)
        current_code += 1 # 다음 코드 값을 위해 1 증가

    return canonical_codes

# 5. 압축 및 복호화 테스트
if __name__ == "__main__":
    # 입력 데이터와 빈도수
    data = "BEEP BOOP KEEPS"
    frequencies = defaultdict(int)
    for char in data:
        frequencies[char] += 1

    # 트리 및 일반 코드 생성
    root = build_huffman_tree(frequencies)
    codes = {}
    generate_codes(root, "", codes)

    print("--- 일반 허프만 코드 ---")
    for char, code in codes.items():
        print(f"'{char}': {code}")

    # 정규 허프만 코드 생성
    canonical_codes = generate_canonical_codes(codes)
    
    print("\n--- 정규 허프만 코드 ---")
    for char, code in canonical_codes.items():
        print(f"'{char}': {code}")

    # 압축 예시
    encoded_text = "".join(canonical_codes[char] for char in data)
    print(f"\n인코딩된 비트열:\n{encoded_text}")
