# 작업 전 ppt/AI_Planner.md와 ppt/Code_Plans.md를 확인한다.
"""브레이크댄스와 초풍마스터의 입력을 판정한다."""
from pico2d import SDLK_DOWN, SDLK_LEFT, SDLK_RIGHT, SDLK_UP


class ComboBattle:
    DANCE = (SDLK_RIGHT, SDLK_DOWN, SDLK_LEFT, SDLK_UP, SDLK_RIGHT)
    WIND = (SDLK_RIGHT, None, SDLK_DOWN, SDLK_RIGHT)
    RESULT_SECONDS = .8
