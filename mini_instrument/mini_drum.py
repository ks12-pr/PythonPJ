import pygame
import sys

# 初期化
pygame.init()
pygame.mixer.init()

# 画面作成
screen = pygame.display.set_mode((600, 300))
pygame.display.set_caption("ドラム演奏アプリ")

# ドラム音の設定
drum_sounds = {
    pygame.K_a: "kick.wav",    # キックドラム
    pygame.K_s: "snare.wav",   # スネアドラム
    pygame.K_d: "hihat.wav",   # ハイハット
    pygame.K_f: "tom1.wav",    # トム1
    pygame.K_g: "tom2.wav",    # トム2
    pygame.K_h: "crash.wav",   # クラッシュシンバル
    pygame.K_j: "ride.wav"     # ライドシンバル
}

# サウンドをロード
sounds = {key: pygame.mixer.Sound(file) for key, file in drum_sounds.items()}

# 鍵盤の設定
key_order = list(drum_sounds.keys())
key_labels = ['A', 'S', 'D', 'F', 'G', 'H', 'J']
pressed_keys = set()

def draw_keys():
    key_width = screen.get_width() // len(key_order)
    key_height = screen.get_height()
    for i, key in enumerate(key_order):
        x = i * key_width
        rect = pygame.Rect(x, 0, key_width, key_height)
        color = (200, 200, 200) if key not in pressed_keys else (255, 180, 80)
        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, (0, 0, 0), rect, 2)
        # キーラベル描画
        font = pygame.font.SysFont(None, 36)
        label = font.render(key_labels[i], True, (0, 0, 0))
        label_rect = label.get_rect(center=(x + key_width // 2, key_height - 30))
        screen.blit(label, label_rect)

# メインループ
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key in sounds:
                sounds[event.key].play()
                pressed_keys.add(event.key)
        elif event.type == pygame.KEYUP:
            if event.key in pressed_keys:
                pressed_keys.discard(event.key)

    screen.fill((50, 50, 50))
    draw_keys()
    pygame.display.flip()

pygame.quit()
sys.exit()