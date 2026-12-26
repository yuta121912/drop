import pyxel

pyxel.init(250, 200, title="apples")
pyxel.load("my_drop_game.pyxres")
bombs = [
    {"x": 30, "y": 10, "speed": 5, "score": -20, "alive": True},
    {"x": 80, "y": 20, "speed": 4, "score": -10, "alive": True}
]

apples = [
    {"x": 30, "y": 10, "speed": 5, "score": 20, "alive": True},
    {"x": 80, "y": 20, "speed": 4, "score": 10, "alive": True}
]

player = {"x": 10, "y": pyxel.height - 25, "w": 15, "h": 20, "speed": 5}
timer = 1000
score = 0
game_state = "title"
# 当たり判定を調べる関数
def is_hit(player, apple):
    if(player["x"] < apple["x"] + 10 and
           player["x"] + player["w"] > apple["x"] and
           player["y"] < apple["y"] + 10 and
           player["y"] + player["h"] > apple["y"]):
        return True
    else:
        return False

def is_hit(player,bomb ):
    if(player["x"] < bomb["x"] + 10 and
           player["x"] + player["w"] > bomb["x"] and
           player["y"] < bomb["y"] + 10 and
           player["y"] + player["h"] > bomb["y"]):
        return True
    else:
        return False
def restart():
    global apples, bombs, timer, score, game_state

    apples = []
    bombs = []
    timer = 1000
    score = 0
    game_state = "title"

    player["x"] = 10
    player["y"] = pyxel.height - 25
    
def update():
    global apples, bombs, timer, score, game_state
    # Qキーでタイトル画面に戻る
    if pyxel.btnp(pyxel.KEY_Q):
        restart()
        return


    # タイトル画面の処理
    if game_state == "title":
        if pyxel.btnp(pyxel.KEY_RETURN):
            game_state = "playing"
        return

    # ゲーム中の処理
    if score < 0:
        score = 0

    # ゲーム終了    
    if timer <= 0:
        return
    timer -= 1
        
    if timer <= 300:
        if timer % 4 == 0:
            new_apple = {
                "x": pyxel.rndi(0, pyxel.width - 10),
                "y": 0,
                "speed": pyxel.rndf(4, 11),
                "score": pyxel.rndi(10, 30),
            "alive": True
        }
            apples.append(new_apple)
    else:
        if timer % 8 == 0:
                    new_apple = {
                        "x": pyxel.rndi(0, pyxel.width - 10),
                        "y": 0,
                        "speed": pyxel.rndf(4, 11),
                        "score": pyxel.rndi(10, 30),
                    "alive": True
                }
                    apples.append(new_apple)

    if timer % 30 == 0:
            new_bomb = {
                "x": pyxel.rndi(0, pyxel.width - 10),
                "y": 0,
                "speed": pyxel.rndf(2, 7),
                "score": pyxel.rndi(-10, -50),
                "alive": True
            }
            bombs.append(new_bomb)
    # プレイヤーの移動
    # 右移動
    if pyxel.btn(pyxel.KEY_RIGHT):
        player["x"] += player["speed"]
    
    # 左移動
    if pyxel.btn(pyxel.KEY_LEFT):
        player["x"] -= player["speed"]


    # if pyxel.btn(pyxel.KEY_UP):
        # player["y"] -= player["speed"]

    # if pyxel.btn(pyxel.KEY_DOWN):
        # player["y"] += player["speed"]
    if pyxel.btn(pyxel.KEY_Q):
        pyxel.quit()

    # リンゴの落下
    for apple in apples:
        apple["y"] += apple["speed"]

        # もしリンゴが画面の下端を超えたら
        if apple["y"] > pyxel.height:
            # 生存フラグをFalseにする
            apple["alive"] = False
        
        # リンゴとプレイヤーの衝突判定
        if apple["alive"] and is_hit(player, apple):
            apple["alive"] = False
            score += apple["score"]

    # 爆弾の落下
    for bomb in bombs:
        bomb["y"] += bomb["speed"]

        # もし爆弾が画面の下端を超えたら
        if bomb["y"] > pyxel.height:
            # 生存フラグをFalseにする
            bomb["alive"] = False

        # 爆弾とプレイヤーの衝突判定
        if bomb["alive"] and is_hit(player, bomb):
                    bomb["alive"] = False
                    score += bomb["score"]
        

        

    # 生きているリンゴ(alive = True)だけを集めて新しいリストを作る
    new_apples = [] # 新しいリストを用意
    for apple in apples:
        if apple["alive"]: # もしリンゴが生きていたら
            new_apples.append(apple) # 新しいリストに追加
                # 新しいリンゴを追加する
    new_bombs = [] # 新しいリストを用意
    for bomb in bombs:
        if bomb["alive"]: # もし爆弾が生きていたら
            new_bombs.append(bomb) # 新しいリストに追加
                    # 新しい爆弾を追加する
                    
                
    
        
    
    # 元のリストを新しいリストで上書き
    apples = new_apples
    bombs = new_bombs

    if player["x"] < 0:
        player["x"] = 0
    if player["x"] > pyxel.width - player["w"]:
        player["x"] = pyxel.width - player["w"]
    if player["y"] < 0:
        player["y"] = 0
    if player["y"] > pyxel.height - player["h"]:
        player["y"] = pyxel.height - player["h"]
    if timer <= 0:
        timer = 0

def draw():
    pyxel.cls(1)

    # タイトル画面
    if game_state == "title":

        # タイトル
        pyxel.text(100, 50, "DROP GAME", 10)

        # リンゴ
        pyxel.circ(125, 90, 12, 8)
        pyxel.rect(124, 75, 3, 6, 4)

        # スタート案内
        pyxel.text(75, 130, "PRESS ENTER TO START", 7)


        return
    pyxel.rect(70, 0, 100, 200, 3)
    pyxel.rect(70, 178, 100, 20, 9)
    for apple in apples:
        if apple["alive"]:
            pyxel.rect(apple["x"], apple["y"], 10, 10, 8)
        else:
            apple["y"] = 10
            apple["alive"] = True
            pyxel.rect(apple["x"], apple["y"], 10, 10, 8)


    for bomb in bombs:
        if bomb["alive"]:
            pyxel.rect(bomb["x"], bomb["y"], 11, 11, 13)
        else:
             bomb["y"] = 10
             bomb["alive"] = True
             pyxel.rect(bomb["x"], bomb["y"], 11, 11, 6)
            

    pyxel.blt(player["x"], player["y"], 0, 0, 0, player["w"], player["h"], 0)
    # pyxel.rect(player["x"], player["y"], player["w"], player["h"], 5)
    pyxel.text(20, 30, f"Score: {score}", 7)
    pyxel.text(200, 20, f"Time: {timer}", 7)
    if timer <= 300:
        pyxel.text(100, 100, "!!Fever!!", 7)
    
    
    if timer <= 0:
        if score >= 770:
            pyxel.text(100, 100, "YOU WIN!", 7)
            pyxel.text(100, 120, f"Final Score: {score}", 7)
        else:
            pyxel.text(100, 100, "GAME OVER", 7)
            pyxel.text(100, 120, f"Final Score: {score}", 7)

    pyxel.text(15, 15, "Exit early by pressing the Q key", 7)

pyxel.run(update, draw)