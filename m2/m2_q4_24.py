# 次のプログラムを実行した結果として、正しいものはどれか。
def func(a ,b):
    if a ** b <=64:
        return 1
    else:
        return 0 

x = func(4, 3)
y = func(3 , 4)
z = [bool(x), bool(y)]
print(z)

## 解答 ウ.[「True, False」]が表示される。
