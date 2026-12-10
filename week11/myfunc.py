# A11：自分の関数を作る
#
# 手順1　まず、何も変えずに実行する。「合格」「合格」「不合格」と表示されることを確かめる。
# 手順2　answer.md の 2.（関数の仕様）と 3.（呼び出しの例と、期待する戻り値）を先に書く。
# 手順3　関数の名前・引数・中身を、自分のテーマに書きかえる。
#        引数を1つ以上、return を必ず入れる。関数の中に if か for を1つ以上使う。
# 手順4　違う引数で3回以上呼び出し、answer.md の 3. の表と表示が一致するかを確かめる。

def judge(score):
    if score >= 60:
        result = "合格"
    else:
        result = "不合格"
    return result

print(judge(75))
print(judge(60))
print(judge(42))
