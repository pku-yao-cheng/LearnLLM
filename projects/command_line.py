"""
一个简单的命令行小游戏：在网格上移动光标（无障碍物版本）。

- 方向键或 WASD：移动
- r：重置到中心
- q：退出
- 包含边界/绕回两种模式（可通过命令行参数选择）
"""

import argparse
import curses
from dataclasses import dataclass
from typing import Tuple


@dataclass
class CursorState:
    x: int
    y: int


class CursorGame:
    """使用 curses 在终端中移动光标的简易游戏。"""

    def __init__(
        self,
        width: int = 15,
        height: int = 9,
        wrap: bool = False,
        start: Tuple[int, int] | None = None,
    ):
        if width < 3 or height < 3:
            raise ValueError("width 和 height 至少为 3")
        self.width = width
        self.height = height
        self.wrap = wrap
        self.state = CursorState(*(start or (width // 2, height // 2)))
        self._message = "准备就绪，按 WASD 或方向键移动"

    def reset(self):
        self.state = CursorState(self.width // 2, self.height // 2)
        self._message = "已重置到中心"

    def move(self, dx: int, dy: int):
        nx = self.state.x + dx
        ny = self.state.y + dy

        if self.wrap:
            self.state.x = nx % self.width
            self.state.y = ny % self.height
            self._message = "已绕回到另一侧"
        else:
            clamped_x = max(0, min(self.width - 1, nx))
            clamped_y = max(0, min(self.height - 1, ny))
            if clamped_x == self.state.x and clamped_y == self.state.y:
                self._message = "到达边界，无法继续前进"
            else:
                self.state.x, self.state.y = clamped_x, clamped_y
                self._message = "已移动"

    def _draw(self, screen):
        screen.erase()
        max_y, max_x = screen.getmaxyx()
        needed_rows = self.height + 6
        needed_cols = self.width + 4
        if max_y < needed_rows or max_x < needed_cols:
            screen.addstr(0, 0, "窗口太小，请放大终端窗口")
            screen.refresh()
            return

        screen.addstr(0, 0, f"Cursor Game | 网格 {self.width}x{self.height} | {'绕回' if self.wrap else '边界阻挡'}")
        screen.addstr(1, 0, "方向键/WASD 移动 | r 重置 | q 退出")
        screen.addstr(2, 0, f"当前位置: ({self.state.x}, {self.state.y})  状态: {self._message}")

        top = "+" + "-" * self.width + "+"
        screen.addstr(4, 0, top)
        for row in range(self.height):
            line = ["|"]
            for col in range(self.width):
                line.append("@") if (col, row) == (self.state.x, self.state.y) else line.append(".")
            line.append("|")
            screen.addstr(5 + row, 0, "".join(line))
        screen.addstr(5 + self.height, 0, top)
        screen.refresh()

    def _handle_key(self, key: int) -> bool:
        moves = {
            curses.KEY_UP: (0, -1),
            curses.KEY_DOWN: (0, 1),
            curses.KEY_LEFT: (-1, 0),
            curses.KEY_RIGHT: (1, 0),
            ord("w"): (0, -1),
            ord("W"): (0, -1),
            ord("s"): (0, 1),
            ord("S"): (0, 1),
            ord("a"): (-1, 0),
            ord("A"): (-1, 0),
            ord("d"): (1, 0),
            ord("D"): (1, 0),
        }

        if key in moves:
            dx, dy = moves[key]
            self.move(dx, dy)
            return True
        if key in (ord("r"), ord("R")):
            self.reset()
            return True
        if key in (ord("q"), ord("Q")):
            self._message = "退出游戏"
            return False
        if key == -1:
            return True

        self._message = "无效按键，使用 WASD/方向键"
        return True

    def run(self):
        curses.wrapper(self._loop)

    def _loop(self, screen):
        curses.curs_set(0)
        screen.nodelay(False)
        screen.keypad(True)

        running = True
        while running:
            self._draw(screen)
            key = screen.getch()
            running = self._handle_key(key)


def parse_args():
    parser = argparse.ArgumentParser(description="命令行光标移动游戏（无障碍物版）")
    parser.add_argument("--width", type=int, default=15, help="网格宽度，至少 3")
    parser.add_argument("--height", type=int, default=9, help="网格高度，至少 3")
    parser.add_argument("--wrap", action="store_true", help="是否从另一侧绕回")
    parser.add_argument("--start", type=int, nargs=2, metavar=("X", "Y"), help="起始坐标，默认为中心")
    return parser.parse_args()


def main():
    args = parse_args()
    game = CursorGame(width=args.width, height=args.height, wrap=args.wrap, start=tuple(args.start) if args.start else None)
    game.run()


if __name__ == "__main__":
    main()
