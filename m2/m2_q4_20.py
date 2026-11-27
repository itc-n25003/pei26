# 次のプログラムを実行した結果として、正しいものはどれか。
num = 3
list_a = []
while num < 5:
    for i in range(num, 10, 3):
        i -= 6
        list_a.append(i)
    num +=1
print(sum(list_a))

## 解答 ア.「-1」が表示される。
