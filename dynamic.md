```python
class AdaptiveNode:
    def __init__(self, char=None, weight=0, parent=None):
        self.char = char # 현재 노드가 저장하는 문자. 
        # 내부 노드는 문자를 가지지 않고(None), 리프 노드만 실제 문자를 저장함
        self.weight = weight # 해당 노드의 가중치(등장 빈도수)
        self.left = None  # 왼쪽 / 오른쪽 자식 노드
        self.right = None
        self.parent = parent # 부모 노드
        self.order = 0 # 노드 번호(order)
        # Adaptive Huffman의 Sibling Property 유지에 사용
        
class AdaptiveHuffman:
    def __init__(self):
        # 초기 상태에서는 NYT(Not Yet Transmitted) 노드 하나만 존재
        # 아직 등장하지 않은 문자를 의미하는 특수 노드
        self.nyt = AdaptiveNode(char="NYT", weight=0)
        self.root = self.nyt   # 루트도 처음에는 NYT 노드

        # 전체 노드를 저장하는 리스트
        # 노드 순서를 관리하기 위해 사용
        self.nodes = [self.nyt]
        self.char_to_node = {} # 문자 -> 노드 빠른 탐색용 딕셔너리
        self.update_orders() # 초기 노드 번호(order) 부여

    def update_orders(self): # 모든 노드에 번호(order)를 다시 부여하는 함수
        
        # Adaptive Huffman에서는 같은 가중치(weight)를 가진 노드들의 순서를 관리해야 함. 이를 위해 order 값을 사용한다.
        """ 모든 노드에 규칙에 맞게 번호(order)를 다시 부여합니다. """

        # nodes 리스트를 뒤집어서 순서대로 번호를 부여한다.
        for i, node in enumerate(reversed(self.nodes)):
            node.order = i

    def find_highest_order_with_same_weight(self, weight):
       
        """ 같은 가중치를 가진 노드 중 번호(order)가 가장 큰 노드를 찾습니다. """
        # Adaptive Huffman의 Sibling Property 유지를 위해 사용된다.
        for node in reversed(self.nodes):  # nodes를 뒤에서부터 탐색
            if node.weight == weight and node != self.nyt: # weight가 같고 NYT가 아니면 반환
                return node
        return None

    def swap_nodes(self, u, v): # 트리 내에서 두 노드 위치를 교환하는 함수
            
        """ 트리의 두 노드 위치를 서로 교환합니다. """ 
        # Sibling Property를 유지하기 위해 노드의 위치를 서로 바꿔준다.
        
        # 부모가 없거나 부모-자식 관계면 교환하지 않음
        if u.parent is None or v.parent is None or u.parent == v or v.parent == u:
            return
        if u.parent.left == u: # u의 부모가 가리키는 자식을 v로 변경
            u.parent.left = v
        else:
            u.parent.right = v

        if v.parent.left == v: # v의 부모가 가리키는 자식을 u로 변경
            v.parent.left = u
        else:
            v.parent.right = u

        u.parent, v.parent = v.parent, u.parent # 부모 포인터 서로 교환

        idx_u = self.nodes.index(u) # nodes 리스트 내부 위치도 교환
        idx_v = self.nodes.index(v)

        self.nodes[idx_u], self.nodes[idx_v] = self.nodes[idx_v], self.nodes[idx_u]

    def insert_char(self, char): # 새로운 문자가 등장했을 때 호출되는 함수
    
        """ 새 문자가 들어왔을 때 NYT 노드를 분할하여 추가합니다. """
        
        old_nyt = self.nyt # 기존 NYT 저장
        new_nyt = AdaptiveNode(char="NYT", weight=0, parent=old_nyt) # 새로운 NYT 노드 생성 
        new_char_node = AdaptiveNode(char=char, weight=1, parent=old_nyt) # 새 문자 노드 생성

        old_nyt.char = None # 기존 NYT는 내부 노드가 됨
        old_nyt.left = new_nyt  # 왼쪽 자식 -> 새 NYT
        old_nyt.right = new_char_node  # 오른쪽 자식 -> 새 문자 노드

        self.nyt = new_nyt # 현재 NYT 갱신
        self.char_to_node[char] = new_char_node # 문자 노드 등록

        # nodes 리스트 앞에 삽입
        # order 관리 목적
        self.nodes.insert(0, new_char_node)
        self.nodes.insert(0, new_nyt)

        self.update_tree(old_nyt) # 부모부터 weight 갱신 시작

    def update_tree(self, node): # 트리의 가중치를 갱신하는 함수
        
        """ 가중치를 올리고 자매 성질(Sibling Property)을 만족하도록 트리를 재구성합니다. """
        # 문자가 등장할 때마다 1, 2, 3을 루트까지 반복한다.
        # 1. 같은 weight의 노드 탐색
        # 2. 필요하면 swap
        # 3. weight 증가
        
        curr = node

        while curr is not None:

            # 현재 weight와 같은 노드 중 가장 높은 order 노드 탐색
            highest = self.find_highest_order_with_same_weight(curr.weight)
            
            if highest and highest != curr and highest != curr.parent: # swap 조건 검사
                self.swap_nodes(curr, highest)   # 노드 위치 교환
                self.update_orders() # order 재정렬

            curr.weight += 1 # 현재 노드 weight 증가
            curr = curr.parent # 부모 방향으로 이동

    def get_code(self, char): # 특정 문자의 현재 허프만 코드를 구하는 함수
        
        """ 현재 트리 상태를 기준으로 특정 문자의 이진 코드를 구합니다. """
        # 리프 노드에서 루트 방향으로 이동하며 왼쪽이면 0 오른쪽이면 1을 붙인다.
        node = self.char_to_node.get(char) # 문자 노드 찾기

        if not node: # 처음 등장 문자라면 NYT 코드 사용
            node = self.nyt
        code = ""

        while node.parent is not None: # 루트까지 역추적
            if node.parent.left == node: 
                code = "0" + code # 왼쪽 자식이면 0
            else:
                code = "1" + code # 오른쪽 자식이면 1
            node = node.parent # 부모로 이동
        return code

    def encode(self, text): # 문자열 전체를 실시간으로 인코딩하는 함수
        
        """ 전체 텍스트를 실시간으로 인코딩(압축)합니다. """
        # Adaptive Huffman의 핵심: 문자를 읽을 때마다 트리가 계속 변화한다.

        result = []
        seen = set() # 등장 여부 확인용 집합

        for char in text:
            if char not in seen: # 처음 등장한 문자라면
                result.append(self.get_code("NYT")) # 현재 NYT 코드 출력
                result.append(format(ord(char), '08b')) # 새 문자 자체를 8비트 ASCII로 출력
                
                self.insert_char(char) # 트리에 문자 추가
                seen.add(char) # 등장 기록
            else: # 이미 등장했던 문자라면                
                result.append(self.get_code(char)) # 현재 허프만 코드 출력
                self.update_tree(self.char_to_node[char]) # 트리 weight 갱신
        return "".join(result) # 모든 비트열 결합


if __name__ == "__main__":
    data = "BEEP BOOP KEEPS" # 입력 데이터
    adaptive_huffman = AdaptiveHuffman() # 최종 트리 확인용 객체

    print("--- 적응형(동적) 허프만 코드 (최종 트리 기준) ---")
    _ = adaptive_huffman.encode(data)  # 전체 데이터를 한 번 학습
   
    for char in sorted(list(set(data))):  # 최종 허프만 코드 출력
        print(f"'{char}': {adaptive_huffman.get_code(char)}")

    print(f"'NYT': {adaptive_huffman.get_code('NYT')}")  # 현재 NYT 코드 출력

    # 처음부터 다시 실시간 압축 진행
    encoder = AdaptiveHuffman() # 실제 실시간 인코딩용 객체
    encoded_text = encoder.encode(data) # 인코딩 수행

    print("\n인코딩된 비트열:")
    print(encoded_text)
```

---

# Adaptive Huffman 코드 동작 원리 설명

## 1. Adaptive Huffman Coding이란?

Adaptive Huffman Coding은 데이터를 읽으면서 실시간으로 허프만 트리를 갱신하는 압축 알고리즘이다.
일반 허프만 코딩은 전체 데이터의 빈도수를 먼저 계산한 뒤 트리를 생성하지만, Adaptive Huffman은 데이터를 한 글자씩 읽으면서 트리를 계속 수정한다.

즉, 미리 전체 데이터를 알 필요 없이 압축이 가능하다는 특징이 있다.

---

# 2. 기본 구조

이 구현에서는 다음과 같은 요소가 존재한다.

* AdaptiveNode

  * 트리의 각 노드를 표현
* AdaptiveHuffman

  * 허프만 트리 전체 관리
* NYT 노드

  * 아직 등장하지 않은 문자를 의미하는 특수 노드

---

# 3. AdaptiveNode 클래스

AdaptiveNode는 허프만 트리의 한 노드를 의미한다.

각 노드는 다음 정보를 가진다.

* char

  * 실제 문자 저장
  * 내부 노드는 None
* weight

  * 등장 빈도수
* left / right

  * 자식 노드
* parent

  * 부모 노드
* order

  * 노드 번호
  * Sibling Property 유지에 사용

---

# 4. 초기 상태

초기 상태에서는 NYT(Not Yet Transmitted) 노드 하나만 존재한다.

즉, 트리는 다음과 같다.

```text
NYT
```

아직 어떤 문자도 등장하지 않았다는 의미이다.

---

# 5. 새 문자가 등장하는 과정

예를 들어 처음으로 문자 B가 등장했다고 가정한다.

현재 트리:

```text
NYT
```

새 문자가 등장하면 기존 NYT 노드를 분할한다.

```text
        (internal)
        /        \
     NYT          B
```

* 왼쪽: 새로운 NYT
* 오른쪽: 새 문자 B

이때 B의 weight는 1이 된다.

---

# 6. get_code 함수 동작 원리

허프만 코드는 리프 노드에서 루트 방향으로 이동하며 생성한다.

규칙은 다음과 같다.

* 왼쪽 이동 → 0
* 오른쪽 이동 → 1

예시:

```text
        root
       /    \
      A      B
```

* A 코드 = 0
* B 코드 = 1

---

# 7. encode 함수 동작 과정

encode 함수는 문자열을 한 글자씩 읽으면서 압축한다.

## (1) 처음 등장한 문자

처음 등장한 문자라면:

1. 현재 NYT 코드 출력
2. 문자 자체를 8비트 ASCII로 출력
3. 트리에 새 문자 삽입

예:

```text
B 등장
NYT 코드 + 01000010
```

---

## (2) 이미 등장한 문자

이미 등장했던 문자라면:

1. 현재 허프만 코드 출력
2. weight 갱신
3. 트리 재정렬

---

# 8. update_tree 함수 동작 원리

Adaptive Huffman의 핵심 함수이다.

문자가 등장할 때마다:

1. 현재 노드와 같은 weight를 가진 노드 탐색
2. 가장 높은 order를 가진 노드와 swap
3. weight 증가
4. 부모 방향으로 반복

즉, 빈도가 높은 문자가 점점 루트 가까이 이동하게 된다.

---

# 9. Sibling Property란?

Adaptive Huffman에서는 다음 규칙을 유지해야 한다.

* weight가 작은 노드는 앞쪽
* weight가 큰 노드는 뒤쪽
* 같은 weight라면 order 기준 유지

이를 Sibling Property라고 한다.

이 규칙 덕분에 인코더와 디코더가 동일한 트리를 유지할 수 있다.

---

# 10. swap_nodes 함수 역할

같은 weight를 가진 노드가 발견되면 위치를 교환한다.

교환 과정:

1. 부모의 자식 포인터 변경
2. parent 포인터 교환
3. nodes 리스트 위치 교환

이 과정을 통해 트리 구조를 유지하면서 노드 위치만 바꾼다.

---

# 11. 이 코드의 특징

이 구현은 발표용으로 이해하기 쉽게 작성되어 있다.

특징:

* 새 문자는 ASCII 8비트로 출력
* 실시간 트리 갱신 구현
* Sibling Property 구현
* 동적 허프만 구조 구현

---

# 12. 일반 허프만과의 차이

## 일반 허프만 코딩

* 전체 데이터 필요
* 빈도수 먼저 계산
* 트리 한 번 생성
* 트리 고정

## Adaptive Huffman

* 실시간 처리 가능
* 빈도수 미리 몰라도 됨
* 데이터 입력마다 트리 변경
* 스트리밍 압축 가능

---

# 13. 전체 흐름 요약

Adaptive Huffman의 전체 동작 순서는 다음과 같다.

```text
문자 입력
   ↓
처음 등장?
   ↓
YES ---------------- NO
↓                     ↓
NYT 코드 출력        현재 코드 출력
문자 ASCII 출력      weight 증가
트리 삽입            트리 재정렬
   ↓                     ↓
트리 갱신(update_tree)
   ↓
다음 문자 처리
```
