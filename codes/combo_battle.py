# 작업 전 ppt/AI_Planner.md와 ppt/Code_Plans.md를 확인한다.
"""브레이크댄스와 초풍마스터의 입력을 판정한다."""
from math import pi
from codes.animation import draw_frame
from pico2d import SDLK_DOWN, SDLK_LEFT, SDLK_RIGHT, SDLK_UP


class ComboBattle:
    DANCE = (SDLK_RIGHT, SDLK_DOWN, SDLK_LEFT, SDLK_UP, SDLK_RIGHT)
    WIND = (SDLK_RIGHT, None, SDLK_DOWN, SDLK_RIGHT)
    RESULT_SECONDS = .8
    CHORD_WINDOW = .08

    def __init__(self, now, wind):
        # 두 제약 모두 3초 동안 입력을 받는다.
        self.wind = wind
        self.sequence = self.WIND if wind else self.DANCE
        self.deadline = now + 3
        self.index = 0
        self.result_at = None
        self.chord_started = None  # 동시 입력이 두 키 이벤트로 나뉘는 짧은 간격을 허용한다.
        self.won = False

    def advance(self, now):
        self.index += 1
        if self.index == len(self.sequence):
            self.won, self.result_at = True, now

    def release(self, now, held):
        # 오른쪽을 뗀 뒤 방향키가 하나도 눌리지 않은 상태를 확인한다.
        if self.wind and self.index == 1 and self.result_at is None and not held and now < self.deadline:
            self.advance(now)

    def press(self, now, key, held):
        if self.result_at is not None or now >= self.deadline:
            return
        if self.wind and self.index == 3:
            self.press_chord(now, key, held)
        elif key == self.sequence[self.index]:
            self.advance(now)
        else:
            self.result_at = now

    def press_chord(self, now, key, held):
        # 두 키의 누름 순서와 관계없이 함께 눌린 상태를 확인한다.
        self.update(now)
        if key not in (SDLK_DOWN, SDLK_RIGHT):
            self.result_at = now
        elif self.result_at is None and {SDLK_DOWN, SDLK_RIGHT} <= held:
            self.advance(now)
        elif key == SDLK_RIGHT and self.chord_started is None:
            self.chord_started = now

    def update(self, now):
        # 제한시간을 넘기면 한 번만 실패 결과 시각을 기록한다.
        chord_expired = self.chord_started is not None and now - self.chord_started > self.CHORD_WINDOW
        if self.result_at is None and (now >= self.deadline or chord_expired):
            self.result_at = now

    def finished(self, now):
        return self.result_at is not None and now >= self.result_at + self.RESULT_SECONDS

    def draw_cues(self, sheet):
        # 적 왼쪽에 효과 시트의 방향과 무입력 별을 입력 순서대로 표시한다.
        arrows = {SDLK_LEFT: 0, SDLK_RIGHT: 1, SDLK_UP: 2, SDLK_DOWN: 3}
        for i, key in enumerate(self.sequence):
            diagonal = self.wind and i == 3
            frame = (0, 0) if key is None else (1, arrows[SDLK_DOWN if diagonal else key])
            draw_frame(sheet, 2, 4, frame, 160 + i * 28, 345, 27, 27, pi / 4 if diagonal else 0)
