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
        if u.parent.left == u: u.parent.left = v
        else: u.parent.right = v
        if v.parent.left == v: v.parent.left = u
        else: v.parent.right = u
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
                # 1. NYT 부모 코드 추가
                result.append(self.get_code("NYT"))
                # 2. 신규 문자 아스키 8비트 추가 (실제 비트열 가산)
                result.append(format(ord(char), '08b'))
                self.insert_char(char)
                seen.add(char)
            else:
                # 기존 문자면 현재 유동적인 트리 코드 추가
                result.append(self.get_code(char))
                self.update_tree(self.char_to_node[char])
                
        return "".join(result)

if __name__ == "__main__":
    data = "ALGORIGHM"
    
    # 실시간 인코딩 진행
    encoder = AdaptiveHuffman()
    encoded_text = encoder.encode(data)
    
    # --- 압축률 계산 및 출력 ---
    original_bits = len(data) * 8
    compressed_bits = len(encoded_text)
    compression_ratio = (1 - (compressed_bits / original_bits)) * 100

    print("=== [3] 동적(적응형) 허프만 코딩 압축 결과 ===")
    print(f"실시간 인코딩 비트열:\n{encoded_text}")
    print("-" * 40)
    print(f"원문 데이터   : {data} (총 {len(data)} 글자)")
    print(f"압축 전 크기  : {original_bits} bits")
    print(f"압축 후 크기  : {compressed_bits} bits")
    
    # 데이터가 아주 짧을 때는 NYT 확장용 8비트 오버헤드가 커서 오히려 늘어날 수 있음을 안내
    if compression_ratio < 0:
        print(f"실제 압축률   : {abs(compression_ratio):.2f}% 증가 (데이터가 짧아 초기 오버헤드 발생)")
    else:
        print(f"실제 압축률   : {compression_ratio:.2f}% 감소")
    print("-" * 40)
