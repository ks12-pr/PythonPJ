import pygame
import sys

# 初期化
pygame.init()

# 画面サイズ
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("マリオ風ゲーム")

# 色の定義
WHITE = (255, 255, 255)
BLUE = (135, 206, 250)
GREEN = (0, 255, 0)
BROWN = (139, 69, 19)
RED = (255, 0, 0)

# FPS
clock = pygame.time.Clock()
FPS = 60

# プレイヤー設定
player_size = (40, 50)
player_pos = [100, HEIGHT - player_size[1] - 50]
player_speed = 5
player_jump = -15
gravity = 1
player_velocity_y = 0
is_jumping = False

# プラットフォーム設定
platforms = [
    pygame.Rect(0, HEIGHT - 50, WIDTH, 50),  # 地面
    pygame.Rect(200, 300, 100, 20),         # 足場1
    pygame.Rect(400, 200, 100, 20),         # 足場2
    pygame.Rect(600, 150, 100, 20)          # 足場3
]

# 敵キャラクター設定
enemy_size = (40, 40)
enemy_pos = [500, HEIGHT - enemy_size[1] - 50]
enemy_speed = 2

# ゴール設定
goal = pygame.Rect(750, HEIGHT - 100, 40, 50)

# ゲームループ
running = True
while running:
    screen.fill(BLUE)  # 背景色

    # イベント処理
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # キー入力
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_pos[0] -= player_speed
    if keys[pygame.K_RIGHT]:
        player_pos[0] += player_speed
    if keys[pygame.K_SPACE] and not is_jumping:
        player_velocity_y = player_jump
        is_jumping = True

    # 重力の適用
    player_velocity_y += gravity
    player_pos[1] += player_velocity_y

    # 地面との衝突判定
    if player_pos[1] + player_size[1] >= HEIGHT - 50:
        player_pos[1] = HEIGHT - 50 - player_size[1]
        player_velocity_y = 0
        is_jumping = False

    # プラットフォームとの衝突判定
    player_rect = pygame.Rect(player_pos[0], player_pos[1], *player_size)
    for platform in platforms:
        if player_rect.colliderect(platform) and player_velocity_y > 0:
            player_pos[1] = platform.top - player_size[1]
            player_velocity_y = 0
            is_jumping = False

    # 敵の移動
    enemy_pos[0] += enemy_speed
    if enemy_pos[0] <= 0 or enemy_pos[0] + enemy_size[0] >= WIDTH:
        enemy_speed *= -1

    # ゴール判定
    if player_rect.colliderect(goal):
        print("ゴールしました！")
        running = False

    # 描画
    pygame.draw.rect(screen, GREEN, platforms[0])  # 地面
    for platform in platforms[1:]:
        pygame.draw.rect(screen, BROWN, platform)  # 足場
    pygame.draw.rect(screen, RED, pygame.Rect(*enemy_pos, *enemy_size))  # 敵
    pygame.draw.rect(screen, WHITE, player_rect)  # プレイヤー
    pygame.draw.rect(screen, (255, 215, 0), goal)  # ゴール

    # 画面更新
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()