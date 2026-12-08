# 작업 전 ppt/AI_Planner.md와 ppt/Code_Plans.md를 확인한다.
"""벽 없는 미로의 낙하 눈물과 결과 이미지를 처리한다."""
from math import tau
from random import randrange
from pico2d import draw_rectangle
from codes.explosion_battle import ExplosionBattle


class TearMaze:
    INTERVAL, SPEED, RADIUS = .28, 450, 16
