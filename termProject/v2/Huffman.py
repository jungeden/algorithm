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

if __name__ == "__main__":
    # 측정용 데이터 (성능 차이를 확인하기 위해 문자열을 키웠습니다)
    data = "BEEP BOOP KEEPS" * 2000 
    
    # --- 시간 측정 시작 ---
    start_time = time.perf_counter()
    
    frequencies = defaultdict(int)
    for char in data:
        frequencies[char] += 1
        
    root = build_huffman_tree(frequencies)
    codes = {}
    generate_codes(root, "", codes)
    
    encoded_text = "".join(codes[char] for char in data)
    
    end_time = time.perf_counter()
    # --- 시간 측정 종료 ---
    
    print("=== 일반 허프만 코딩 결과 ===")
    print(f"데이터 길이: {len(data)} 자")
    print(f"순수 수행 시간: {end_time - start_time:.6f} 초")
