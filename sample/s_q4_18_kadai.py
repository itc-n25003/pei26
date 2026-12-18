'''
1. Python の文字列メソッド「replace」と「startswith」について調べてください。
2. 調べた内容をもとに、それぞれのメソッドを使った簡単なコード例を自分で作成してください。
3. 作成したコードが正しく動作することを実行確認してください
'''
a = 'Nice to meet you'

a.replace('N','n') if a.startswith('N') else a

print(a) 
