# 입문자 수준에서 로직을 이해하기 위해 핵심 개념(NYT, 가중치 증가)을 시뮬레이션합니다.
class DynamicNode:
    def __init__(self, char=None, weight=0, parent=None):
        self.char = char
        self.weight = weight
        self.left = None
        self.right = None
        self.parent = parent

def update_tree(root, char, seen_chars):
    # PPT 핵심 원리: NYT 노드를 통한 새 글자 확장 및 가중치 부여
    if char not in seen_chars:
        print(f"[신규 문자 '{char}' 발견] NYT 노드에서 분할하여 추가합니다.")
        seen_chars.add(char)
        # 실제 알고리즘은 노드 교환(Swap)이 일어나지만, 여기서는 가중치 업데이트 개념만 구현
    else:
        print(f"[기존 문자 '{char}' 발견] 해당 노드의 가중치를 올리고 트리를 재구성합니다.")

# 동적 허프만 코딩은 실시간으로 트리가 변하는 것이 핵심입니다.
data = "ABACADA"
seen = set()
print("=== 동적 허프만 코딩 과정 (시뮬레이션) ===")
for char in data:
    update_tree(None, char, seen)
