# 작업 전 ppt/AI_Planner.md와 ppt/Code_Plans.md를 확인한다.
"""벽 없는 미로의 낙하 눈물과 결과 이미지를 처리한다."""
from math import tau
from random import randrange
from pico2d import draw_rectangle
from codes.explosion_battle import ExplosionBattle


class TearMaze:
    INTERVAL, SPEED, RADIUS = .28, 450, 16

    def __init__(self, now):
        # 첫 눈물은 시작 직후 위쪽에 생성한다.
        self.next_drop = now + self.INTERVAL
        self.last_update = now
        self.drops = []
        self.result_at = None
        self.won = False

    def spawn(self, maze, now):
        # 미로의 열 중심에서 생성하고 낙하 중 X좌표는 바꾸지 않는다.
        top = maze.center((0, 0))[1] + maze.cell_size / 2
        while self.next_drop <= now:
            x, _ = maze.center((0, randrange(maze.size)))
            self.drops.append((x, top, self.next_drop))
            self.next_drop += self.INTERVAL

    def update(self, maze, position, now):
        self.spawn(maze, now)
        px, py = maze.center(position)
        for x, top, start in self.drops:
            y = top - self.SPEED * (now - start)
            previous_y = top - self.SPEED * max(0, self.last_update - start)
            if abs(px - x) < self.RADIUS and y - self.RADIUS <= py <= previous_y + self.RADIUS:
                self.resolve(now, False)
        self.clear_fallen(maze, now)

    def clear_fallen(self, maze, now):
        # 미로 아래를 완전히 벗어난 눈물은 다음 프레임에서 제거한다.
        duration = (maze.DISPLAY_SIZE + self.RADIUS) / self.SPEED
        self.drops = [drop for drop in self.drops if now - drop[2] <= duration]
        self.last_update = now

    def resolve(self, now, won):
        if self.result_at is None:
            self.result_at, self.won = now, won

    def finished(self, now):
        return self.result_at is not None and now - self.result_at >= ExplosionBattle.RESULT_SECONDS

    def draw_drops(self, now):
        # 파란 눈물은 상단이 좁고 하단이 넓은 모양으로 그린다.
        for x, top, start in self.drops:
            y = top - self.SPEED * (now - start)
            for offset, width in ((9, 3), (3, 6), (-3, 9), (-9, 6)):
                draw_rectangle(x - width, y + offset, x + width, y + offset + 5, 48, 151, 255, filled=True)

    def draw_result(self, assets, now):
        # 폭발 제약의 확대 시간을 재사용하고 이미지 비율을 유지한다.
        image = assets.tear_clear if self.won else assets.tear_hit
        progress = min(1.0, (now - self.result_at) / ExplosionBattle.GROWTH_SECONDS)
        size = 70 + 280 * (1 - (1 - progress) ** 2)
        scale = size / max(image.w, image.h)
        image.clip_composite_draw(0, 0, image.w, image.h, tau * progress, '',
                                  300, 300, image.w * scale, image.h * scale)
