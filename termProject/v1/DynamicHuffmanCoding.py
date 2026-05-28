class AdaptiveNode:
    def __init__(self, char=None, weight=0, parent=None):
        self.char = char        # 문자 (리프 노드만 가짐)
        self.weight = weight    # 빈도수(가중치)
        self.left = None
        self.right = None
        self.parent = parent
        self.order = 0          # 노드 번호 (Sibling Property 유지를 위함)

class AdaptiveHuffman:
    def __init__(self):
        # NYT(초기 빈 노드) 생성
        self.nyt = AdaptiveNode(char="NYT", weight=0)
        self.root = self.nyt
        self.nodes = [self.nyt] # 번호 배정을 위한 노드 리스트
        self.char_to_node = {}  # 빠른 조회를 위한 맵
        self.update_orders()

    def update_orders(self):
        """ 모든 노드에 규칙에 맞게 번호(order)를 다시 부여합니다. """
        for i, node in enumerate(reversed(self.nodes)):
            node.order = i

    def find_highest_order_with_same_weight(self, weight):
        """ 같은 가중치를 가진 노드 중 번호(order)가 가장 큰 노드를 찾습니다. """
        for node in reversed(self.nodes):
            if node.weight == weight and node != self.nyt:
                return node
        return None

    def swap_nodes(self, u, v):
        """ 트리의 두 노드 위치를 서로 교환합니다. """
        if u.parent is None or v.parent is None or u.parent == v or v.parent == u:
            return

        # 부모의 자식 포인터 변경
        if u.parent.left == u: u.parent.left = v
        else: u.parent.right = v

        if v.parent.left == v: v.parent.left = u
        else: v.parent.right = u

        # 부모 포인터 교환
        u.parent, v.parent = v.parent, u.parent

        # 노드 리스트 내 위치도 교환
        idx_u, idx_v = self.nodes.index(u), self.nodes.index(v)
        self.nodes[idx_u], self.nodes[idx_v] = self.nodes[idx_v], self.nodes[idx_u]

    def insert_char(self, char):
        """ 새 문자가 들어왔을 때 NYT 노드를 분할하여 추가합니다. """
        old_nyt = self.nyt
        
        # 새로운 NYT와 새 문자 노드 생성
        new_nyt = AdaptiveNode(char="NYT", weight=0, parent=old_nyt)
        new_char_node = AdaptiveNode(char=char, weight=1, parent=old_nyt)
        
        old_nyt.char = None
        old_nyt.left = new_nyt
        old_nyt.right = new_char_node
        
        self.nyt = new_nyt
        self.char_to_node[char] = new_char_node
        
        # 리스트에 노드 추가 (새 NYT가 맨 앞, 그다음 새 문자 노드)
        self.nodes.insert(0, new_char_node)
        self.nodes.insert(0, new_nyt)
        
        # 부모 노드의 가중치 업데이트 시작
        self.update_tree(old_nyt)

    def update_tree(self, node):
        """ 가중치를 올리고 자매 성질(Sibling Property)을 만족하도록 트리를 재구성합니다. """
        curr = node
        while curr is not None:
            # 현재 가중치와 같으면서 번호가 가장 큰 노드 탐색
            highest = self.find_highest_order_with_same_weight(curr.weight)
            if highest and highest != curr and highest != curr.parent:
                self.swap_nodes(curr, highest)
                self.update_orders()
            
            curr.weight += 1
            curr = curr.parent

    def get_code(self, char):
        """ 현재 트리 상태를 기준으로 특정 문자의 이진 코드를 구합니다. """
        node = self.char_to_node.get(char)
        if not node:
            node = self.nyt # 처음 등장하는 문자라면 NYT 코드 리턴
            
        code = ""
        while node.parent is not None:
            if node.parent.left == node:
                code = "0" + code
            else:
                code = "1" + code
            node = node.parent
        return code

    def encode(self, text):
        """ 전체 텍스트를 실시간으로 인코딩(압축)합니다. """
        result = []
        seen = set()
        
        for char in text:
            if char not in seen:
                # 1. NYT의 현재 코드를 먼저 붙임
                result.append(self.get_code("NYT"))
                # 2. 처음 나온 문자이므로 고정 비트(여기서는 알기 쉽게 문자의 아스키 이진수) 대용으로 표현식 지정
                # 발표용 예시이므로 직관성을 위해 [char] 형태로 비트열에 결합
                result.append(format(ord(char), '08b'))
                # 3. 트리에 새로 삽입
                self.insert_char(char)
                seen.add(char)
            else:
                # 이미 존재하면 현재 트리에서 구한 코드를 붙이고 가중치 갱신
                result.append(self.get_code(char))
                self.update_tree(self.char_to_node[char])
                
        return "".join(result)

if __name__ == "__main__":
    data = "BEEP BOOP KEEPS"
    
    # 최종 결과용 트리와 실시간 암호화용 객체 분리 생성
    adaptive_huffman = AdaptiveHuffman()
    
    print("--- 적응형(동적) 허프만 코드 (최종 트리 기준) ---")
    # 원리 설명을 위해 전제 데이터를 한 번 쭉 학습시킨 후의 최종 코드 상태를 보여줍니다.
    # (적응형은 실시간으로 코드가 변하므로, 진행 단계마다 코드가 바뀝니다)
    _ = adaptive_huffman.encode(data)
    
    for char in sorted(list(set(data))):
        print(f"'{char}': {adaptive_huffman.get_code(char)}")
    print(f"'NYT': {adaptive_huffman.get_code('NYT')}")

    # 처음부터 다시 실시간 압축 진행
    encoder = AdaptiveHuffman()
    encoded_text = encoder.encode(data)
    
    print(f"\n인코딩된 비트열 (NYT코드 + 신규문자8bit 혹은 기존코드의 연속):")
    print(encoded_text)




