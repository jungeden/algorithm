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
    # 보기 좋게 알파벳 순으로 정렬하여 출력
    for char, code in sorted(codes.items()):
        print(f"'{char}': {code}")

    # 압축 예시
    encoded_text = "".join(codes[char] for char in data)
    print(f"\n인코딩된 비트열:\n{encoded_text}")
print("=== 일반 허프만 코딩 결과 ===")
for char, code in sorted(codes.items()):
    print(f"문자: {char} | 코드: {code}")
