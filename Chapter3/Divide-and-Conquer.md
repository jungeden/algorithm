# 분할정복(Divide-and-Conquer) 알고리즘

~~~

MergeSort(A, p, q)
입력: A[p]~A[q]
출력: 정렬된 A[p]~A[q]

~~~

~~~

if (p<q)
    k=⌊(p+q)/2⌋
    MergeSort(A,p,k)
    MergeSort(A,k+1,q)
    A[p]~A[k]와 A[K+1]~A[q]를 합병한다.

~~~

~~~
A = [37, 10, 22, 30, 35, 13, 25, 24]

p=0, q=7
~~~

~~~
if (0<7)
- k=⌊(0+7)/2⌋=3
- MergeSort(A,0,3) 
    
    → if (0<3)
    - k=⌊(0+3)/2⌋=1
    - MergeSort(A,0,1)

        → if (0<1)
        - k=⌊(0+1)/2⌋=0
        - MergeSort(A,0,0)

           → ~~if (0<0)~~
        - MergeSort(A,1,1)

            → ~~if (1<1)~~

        - A[0]~A[0] & A[1]~A[1] → 10, 37 합병

    - MergeSort(A,2,3)

        → if (2<3)
        - k=⌊(2+3)/2⌋=2
        - MergeSort(A,2,2)

            → ~~if (2<2)~~

        - MergeSort(A,3,3)

            → ~~if (3<3)~~

        - A[2]~A[2] & A[3]~A[3] → 22,30 합병

    - A[0]~A[1] & A[2]~A[3] → 10, 22, 30, 37 합병

- MergeSort(A,4,7)

    → if (4<7)
    - k=⌊(4+7)/2⌋=5
    - MergeSort(A,4,5)

        → if (4<5)
        - k=⌊(4+5)/2⌋=4
        - MergeSort(A,4,4)

            ~~→ if (4<4)~~
        - MergeSort(A,5,5)

            ~~→ if (5<5)~~

        - A[4]~A[4] & A[5]~A[5] → 13, 35 합병

    - MergeSort(A,6,7)

        → if (6<7)
        - k=⌊(6+7)/2⌋=6
        - MergeSort(A,6,6)
         
            ~~→ if (6<6)~~
        - MergeSort(A,7,7)

            ~~→ if (7<7)~~

        - A[6]~A[6] & A[7]~A[7] → 24, 25 합병

    - A[4]~A[5] & A[6]~A[7] → 13, 24, 25, 35 합병

- A[0]~A[3] & A[4]~A[7] → 10, 13, 22, 24, 25, 30, 35, 37 합병
~~~
