import sys
import os
import time
import pickle


class AdaptiveNode:
    def __init__(self, char=None, weight=0, parent=None):
        self.char = char
        self.weight = weight
        self.left = None
        self.right = None
        self.parent = parent
        self.order = 0


class AdaptiveHuffman:
    def __init__(self):
        self.nyt = AdaptiveNode(char="NYT", weight=0)
        self.root = self.nyt
        self.nodes = [self.nyt]
        self.char_to_node = {}
        self.update_orders()

    def update_orders(self):
        for i, node in enumerate(reversed(self.nodes)):
            node.order = i

    def find_highest_order_with_same_weight(self, weight):
        for node in reversed(self.nodes):
            if node.weight == weight and node != self.nyt:
                return node
        return None

    def swap_nodes(self, u, v):
        if u.parent is None or v.parent is None or u.parent == v or v.parent == u:
            return
        if u.parent.left == u:
            u.parent.left = v
        else:
            u.parent.right = v
        if v.parent.left == v:
            v.parent.left = u
        else:
            v.parent.right = u
        u.parent, v.parent = v.parent, u.parent
        idx_u, idx_v = self.nodes.index(u), self.nodes.index(v)
        self.nodes[idx_u], self.nodes[idx_v] = self.nodes[idx_v], self.nodes[idx_u]

    def insert_char(self, char):
        old_nyt = self.nyt
        new_nyt = AdaptiveNode(char="NYT", weight=0, parent=old_nyt)
        new_char_node = AdaptiveNode(char=char, weight=1, parent=old_nyt)
        old_nyt.char = None
        old_nyt.left = new_nyt
        old_nyt.right = new_char_node
        self.nyt = new_nyt
        self.char_to_node[char] = new_char_node
        self.nodes.insert(0, new_char_node)
        self.nodes.insert(0, new_nyt)
        self.update_tree(old_nyt)

    def update_tree(self, node):
        curr = node
        while curr is not None:
            highest = self.find_highest_order_with_same_weight(curr.weight)
            if highest and highest != curr and highest != curr.parent:
                self.swap_nodes(curr, highest)
                self.update_orders()
            curr.weight += 1
            curr = curr.parent

    def get_code(self, char):
        node = self.char_to_node.get(char)
        if not node:
            node = self.nyt
        code = ""
        while node.parent is not None:
            if node.parent.left == node:
                code = "0" + code
            else:
                code = "1" + code
            node = node.parent
        return code

    def encode(self, text):
        result = []
        seen = set()
        for char in text:
            if char not in seen:
                result.append(self.get_code("NYT"))
                result.append(format(ord(char), '08b'))
                self.insert_char(char)
                seen.add(char)
            else:
                result.append(self.get_code(char))
                self.update_tree(self.char_to_node[char])
        return "".join(result)


def bits_to_bytes(bit_string):
    """비트 문자열을 바이트로 변환 (패딩 포함)"""
    padding = (8 - len(bit_string) % 8) % 8
    bit_string += "0" * padding
    byte_array = bytearray()
    for i in range(0, len(bit_string), 8):
        byte_array.append(int(bit_string[i:i+8], 2))
    return bytes(byte_array), padding


def compress_file(input_path):
    """단일 파일을 동적(적응형) 허프만으로 압축"""
    with open(input_path, "r", encoding="utf-8") as f:
        data = f.read()

    if not data:
        print(f"  [경고] '{input_path}' 파일이 비어 있습니다.")
        return

    original_size_bytes = os.path.getsize(input_path)

    # --- 시간 측정 시작 ---
    start_time = time.perf_counter()

    encoder = AdaptiveHuffman()
    encoded_bits = encoder.encode(data)

    end_time = time.perf_counter()
    # --- 시간 측정 종료 ---

    compressed_bytes, padding = bits_to_bytes(encoded_bits)

    # 출력 파일 저장
    # 동적 허프만은 복호화 시 트리를 재구성하므로 코드 테이블 불필요,
    # 패딩 정보(1바이트)와 압축 데이터만 저장
    base_name = os.path.splitext(os.path.basename(input_path))[0]

    output_path = f"AdaptiveHuffman/{base_name}_AH.bin"
    with open(output_path, "wb") as f:
        f.write(bytes([padding]))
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
        print("사용법: python Adaptive.py <파일1> [파일2] ...")
        print("예시:  python Adaptive.py sample.txt data.txt")
        sys.exit(1)

    print("=" * 55)
    print("        동적(적응형) 허프만 코딩 압축")
    print("=" * 55)

    for input_path in sys.argv[1:]:
        if not os.path.isfile(input_path):
            print(f"\n  [오류] '{input_path}' 파일을 찾을 수 없습니다.")
            continue
        compress_file(input_path)

    print("\n" + "=" * 55)
    print("압축 완료.")
