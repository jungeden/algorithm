def generate_canonical_codes(char_lengths):
    # 1. PPT Slide 20: 길이를 기준으로 정렬 (길이가 같으면 알파벳순)
    sorted_chars = sorted(char_lengths.items(), key=lambda x: (x[1], x[0]))
    
    canonical_codes = {}
    current_code = 0
    prev_len = sorted_chars[0][1]

    # 2. 첫 번째 코드 부여 (모두 0으로 시작)
    # 3. Slide 21: 길이 증가 시 왼쪽 시프트, 동일 길이 시 +1 연산
    for char, length in sorted_chars:
        # 길이가 늘어난 만큼 비트를 왼쪽으로 밀어줌 (Shift)
        current_code <<= (length - prev_len)
        
        # 현재 코드 값을 이진수 문자열로 변환하여 저장
        canonical_codes[char] = format(current_code, 'b').zfill(length)
        
        # 다음 코드를 위해 1 증가
        current_code += 1
        prev_len = length
        
    return canonical_codes

# PPT Slide 19-22 예시 데이터 기반
# A(1), B(3), C(3), D(3), E(4), F(4)
ppt_lengths = {'A': 1, 'B': 3, 'C': 3, 'D': 3, 'E': 4, 'F': 4}

canonical_result = generate_canonical_codes(ppt_lengths)

print("=== 정규(Canonical) 허프만 코딩 결과 ===")
for char, code in sorted(canonical_result.items(), key=lambda x: (len(x[1]), x[1])):
    print(f"문자: {char} | 길이: {ppt_lengths[char]} | 정규 코드: {code}")
