import heapq
from collections import Counter

class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # 우선순위 큐(heapq)에서 빈도수를 기준으로 비교하기 위한 설정
    def __lt__(self, other):
        return self.freq < other.freq

def build_huffman_tree(text):
    # 1. 문자별 빈도수 계산 (Slide 6 예시 참고)
    frequencies = Counter(text)
    heap = [Node(char, freq) for char, freq in frequencies.items()]
    heapq.heapify(heap)

    # 2. 빈도수가 가장 낮은 두 노드를 합쳐 트리를 생성
    while len(heap) > 1:
        node1 = heapq.heappop(heap)
        node2 = heapq.heappop(heap)
        
        merged = Node(None, node1.freq + node2.freq)
        merged.left = node1
        merged.right = node2
        heapq.heappush(heap, merged)

    return heap[0]

def generate_codes(node, current_code="", codes={}):
    if node is None:
        return
    
    # 리프 노드에 도달하면 코드 할당
    if node.char is not None:
        codes[node.char] = current_code
        
    generate_codes(node.left, current_code + "0", codes)
    generate_codes(node.right, current_code + "1", codes)
    return codes

# 실행 예시
data = "AAAAAABBBCCCCDDDEE" # PPT 예시와 유사한 데이터
tree = build_huffman_tree(data)
codes = generate_codes(tree)

print("=== 일반 허프만 코딩 결과 ===")
for char, code in sorted(codes.items()):
    print(f"문자: {char} | 코드: {code}")
