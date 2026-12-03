import math
import pygame

GRID_COLS = 80
COLS, ROWS = 66, 22
POLE_COL = 10
MARGIN = 4
AMP = 2.5
SPEED = 3.0
RAMP = " .:-=+*#%@"

COLORS = {
    "saffron": (255, 153, 51),
    "white": (255, 255, 255),
    "green": (40, 170, 40),
    "blue": (70, 100, 255),
}

CX, CY = COLS / 2, ROWS
R = 0.375 * (2 * ROWS / 3)


def region(col, row):
    
    px, py = col + 0.5, (row + 0.5) * 2
    dx, dy = px - CX, py - CY
    d = math.hypot(dx, dy)
    if d <= R:
        if d > R - 1.2 or d < 1.2:
            return "blue"
        step = math.tau / 24
        off = abs((math.atan2(dy, dx) + step / 2) % step - step / 2)
        if d * math.sin(off) < 0.4:
            return "blue"
    return ("saffron", "white", "green")[row * 3 // ROWS]


def main():
    pygame.init()
    font = pygame.font.SysFont("couriernew,courier,monospace", 12, bold=True)
    cw, ch = font.size("@")[0], font.get_linesize()
    width = GRID_COLS * cw
    height = width * 16 // 9
    total_rows = height // ch
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Wavy Indian Flag")
    clock = pygame.time.Clock()

    def put(surf, text, col, row, color):
        surf.blit(font.render(text, True, color), (col * cw, row * ch))

    bg = pygame.Surface((width, height))
    bg.fill((8, 8, 16))

    ground = [("~", (70, 150, 70)), ("#", (35, 90, 40)), (":", (25, 65, 30))]
    ground_top = total_rows - len(ground)
    for i, (c, color) in enumerate(ground):
        put(bg, c * GRID_COLS, 0, ground_top + i, color)

    row = ground_top
    tiers = [(20, "#", (110, 90, 65), 2), (14, "#", (150, 120, 80), 2), (8, "=", (200, 170, 100), 1)]
    for w, c, color, h in tiers:
        row -= h
        for i in range(h):
            put(bg, c * w, POLE_COL + 1 - w // 2, row + i, color)

    pole_top = total_rows // 6
    for r in range(pole_top, row):
        put(bg, "|", POLE_COL, r, (210, 210, 210))
        put(bg, "|", POLE_COL + 1, r, (110, 110, 110))
    put(bg, "()", POLE_COL, pole_top - 1, (255, 200, 60))

    
    regions = [[region(c, r) for c in range(COLS)] for r in range(ROWS)]
    cache = {}

    def glyph(idx, name):
        key = (idx, name)
        if key not in cache:
            k = 0.45 + 0.55 * idx / (len(RAMP) - 1)
            color = tuple(int(v * k) for v in COLORS[name])
            cache[key] = font.render(RAMP[idx], True, color)
        return cache[key]

    flag_x, flag_top = POLE_COL + 2, pole_top + 1

    t = 0.0
    running = True
    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT or (e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE):
                running = False
        t += clock.tick(30) / 1000

        screen.blit(bg, (0, 0))
        for c in range(COLS):
            amp = AMP * (0.1 + 0.9 * c / COLS)
            phase = 0.22 * c - SPEED * t
            offset = amp * math.sin(phase)
            b = 0.75 + 0.25 * math.cos(phase)
            idx = max(1, min(len(RAMP) - 1, int(b * 9 + 0.5)))
            for r in range(-MARGIN, ROWS + MARGIN):
                fr = math.floor(r - offset)
                if 0 <= fr < ROWS:
                    screen.blit(glyph(idx, regions[fr][c]),
                                ((flag_x + c) * cw, (flag_top + r) * ch))

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()

