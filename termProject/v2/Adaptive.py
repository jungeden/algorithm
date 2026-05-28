import time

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
                result.append(self.get_code("NYT"))
                result.append(format(ord(char), '08b'))
                self.insert_char(char)
                seen.add(char)
            else:
                result.append(self.get_code(char))
                self.update_tree(self.char_to_node[char])
        return "".join(result)

if __name__ == "__main__":
    # 동적 허프만은 매 글자마다 연산하므로 대용량 데이터에서 속도 저하가 확연히 보입니다.
    data = "BEEP BOOP KEEPS" * 2000
    
    # --- 시간 측정 시작 ---
    start_time = time.perf_counter()
    
    encoder = AdaptiveHuffman()
    encoded_text = encoder.encode(data)
    
    end_time = time.perf_counter()
    # --- 시간 측정 종료 ---
    
    print("=== 동적(적응형) 허프만 코딩 결과 ===")
    print(f"데이터 길이: {len(data)} 자")
    print(f"순수 수행 시간: {end_time - start_time:.6f} 초")
