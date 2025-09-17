import pygame
import sys
import numpy as np

# 初期化
pygame.init()
pygame.mixer.init()

# 画面作成
screen = pygame.display.set_mode((800, 200))  # 横幅を拡張
pygame.display.set_caption("ミニピアノ")

# 音階の周波数 (2オクターブ分: ドレミファソラシド)
notes = {
    pygame.K_a: 261.63,  # ド (C4)
    pygame.K_s: 293.66,  # レ (D4)
    pygame.K_d: 329.63,  # ミ (E4)
    pygame.K_f: 349.23,  # ファ (F4)
    pygame.K_g: 392.00,  # ソ (G4)
    pygame.K_h: 440.00,  # ラ (A4)
    pygame.K_j: 493.88,  # シ (B4)
    pygame.K_k: 523.25,  # ド (C5)
    pygame.K_l: 587.33,  # レ (D5)
    pygame.K_z: 659.25,  # ミ (E5)
    pygame.K_x: 698.46,  # ファ (F5)
    pygame.K_c: 783.99,  # ソ (G5)
    pygame.K_v: 880.00,  # ラ (A5)
    pygame.K_b: 987.77,  # シ (B5)
    pygame.K_n: 1046.50  # ド (C6)
}

volume = 0.5  # 音量（0.0～1.0）

# サイン波を作る関数
def make_sound(frequency, duration=0.5):
    sample_rate = 44100
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    wave = volume * np.sin(2 * np.pi * frequency * t)
    audio = (wave * 32767).astype(np.int16)
    audio = np.stack((audio, audio), axis=-1)
    sound = pygame.sndarray.make_sound(audio)
    return sound

# キャッシュしておく
sounds = {key: make_sound(freq) for key, freq in notes.items()}

# 鍵盤の設定
key_order = [pygame.K_a, pygame.K_s, pygame.K_d, pygame.K_f, pygame.K_g, pygame.K_h, pygame.K_j, pygame.K_k, pygame.K_l, pygame.K_z, pygame.K_x, pygame.K_c, pygame.K_v, pygame.K_b, pygame.K_n]
key_labels = ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'Z', 'X', 'C', 'V', 'B', 'N']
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
                sounds[event.key].play(-1)
                pressed_keys.add(event.key)
        elif event.type == pygame.KEYUP:
            if event.key in sounds:
                sounds[event.key].stop()
                pressed_keys.discard(event.key)

    screen.fill((50, 50, 50))
    draw_keys()
    pygame.display.flip()

pygame.quit()
sys.exit()
