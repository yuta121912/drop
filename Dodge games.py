import pyxel
import random

pyxel.init(250, 200, title="apples")
pyxel.load("my_drop_game.pyxres")
apples = [
    {"x": 30, "y": 10, "speed": 1, "Remaininglives": 1, "alive": True},
    {"x": 80, "y": 20, "speed": 1.5, "Remaininglives": 1, "alive": True}
]

player = {"x": 10, "y": pyxel.height - 25, "w": 15, "h": 20, "speed": 4}
timer = 1200
Remaininglives = 6

particles = []
# 当たり3判定を調べる関数
def is_hit(player, apple):
    if(player["x"] < apple["x"] + 10 and
           player["x"] + player["w"] > apple["x"] and
           player["y"] < apple["y"] + 10 and
           player["y"] + player["h"] > apple["y"]):
        return True
    else:
        return False

def update():
    global apples, Remaininglives, timer, particles

    if timer <= 0:
        return
    if Remaininglives <= 0:
        Remaininglives = 0
        pyxel.text(100, 100, "Game Over", 7)
        return
    timer -= 1
    
    if timer % 7 == 0:
        new_apple = {
            "x": pyxel.rndi(0, pyxel.width - 10),
            "y": 0,
            "speed": pyxel.rndf(5, 11),
            "Remaininglives": 1,
            "alive": True
        }
        apples.append(new_apple)
    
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
        if is_hit(player, apple):
            
            # 当たった場合の処理
            apple["alive"] = False
            Remaininglives -= random.randint(1, 2)

    
    # 爆発の粒子を作る
            for i in range(15):
                particles.append({
                    "x": apple["x"] + 5,
                    "y": apple["y"] + 5,
                    "vx": random.uniform(-3, 3),
                    "vy": random.uniform(-3, 3),
                    "life": 15
                })

        

    # 生きているリンゴ(alive = True)だけを集めて新しいリストを作る
    new_apples = [] # 新しいリストを用意
    for apple in apples:
        if apple["alive"]: # もしリンゴが生きていたら
            new_apples.append(apple) # 新しいリストに追加
                # 新しいリンゴを追加する
                
    
        
    
    # 元のリストを新しいリストで上書き
    apples = new_apples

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

    # 粒子を動かす
    for p in particles:
        p["x"] += p["vx"]
        p["y"] += p["vy"]
        p["life"] -= 1

    particles = [p for p in particles if p["life"] > 0]
    
def draw():
    pyxel.cls(3)
    # 爆発エフェクト
    for p in particles:
        pyxel.circ(p["x"], p["y"], 2, 8)
    for apple in apples:
        if apple["alive"]:
            pyxel.rect(apple["x"], apple["y"], 10, 10, 8)
        else:
            apple["y"] = 10
            apple["alive"] = True
            pyxel.rect(apple["x"], apple["y"], 10, 10, 8)

    pyxel.blt(player["x"], player["y"], 0, 0, 0, player["w"], player["h"], 0)
    # pyxel.rect(player["x"], player["y"], player["w"], player["h"], 5)
    pyxel.text(50, 50, f"Remaininglives: {Remaininglives}", 1)
    pyxel.text(200, 20, f"Time: {timer}", 7)
    if Remaininglives <= 0:
            pyxel.text(100, 100, "Game Over", 7)
            return
    
    if timer <= 0:
        if Remaininglives >= 1:
            pyxel.text(100, 100, "You Win!", 7)
            pyxel.text(100, 110, f"Final Remaininglives: {Remaininglives}", 7)
        else:
            pyxel.text(100, 100, "Game Over", 7)
            pyxel.text(100, 110, f"Final Remaininglives: {Remaininglives}", 7)

    pyxel.text(15, 15, "Exit early by pressing the Q key", 7)

pyxel.run(update, draw)