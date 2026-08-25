"""Generate the Pink Iron app icons (pure stdlib, no PIL)."""
import struct, zlib

PINK = (232, 57, 126)
WHITE = (255, 255, 255)

def make(size, path):
    px = [[PINK] * size for _ in range(size)]
    s = size / 512.0
    def rect(x0, y0, x1, y1, color, r=0):
        x0, y0, x1, y1, r = [int(v * s) for v in (x0, y0, x1, y1, r)]
        for y in range(max(0, y0), min(size, y1)):
            for x in range(max(0, x0), min(size, x1)):
                if r:
                    # rounded corners
                    cx = min(max(x, x0 + r), x1 - r)
                    cy = min(max(y, y0 + r), y1 - r)
                    if (x - cx) ** 2 + (y - cy) ** 2 > r * r and (x < x0 + r or x > x1 - r) and (y < y0 + r or y > y1 - r):
                        continue
                px[y][x] = color
    # dumbbell: bar + inner plates + outer plates
    rect(150, 238, 362, 274, WHITE)             # bar
    rect(118, 170, 168, 342, WHITE, r=14)       # left inner plate
    rect(344, 170, 394, 342, WHITE, r=14)       # right inner plate
    rect(74, 204, 110, 308, WHITE, r=12)        # left outer plate
    rect(402, 204, 438, 308, WHITE, r=12)       # right outer plate
    raw = b''.join(b'\x00' + bytes(v for p in row for v in p) for row in px)
    def chunk(tag, data):
        c = tag + data
        return struct.pack('>I', len(data)) + c + struct.pack('>I', zlib.crc32(c) & 0xffffffff)
    png = (b'\x89PNG\r\n\x1a\n'
           + chunk(b'IHDR', struct.pack('>IIBBBBB', size, size, 8, 2, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(raw, 9))
           + chunk(b'IEND', b''))
    open(path, 'wb').write(png)
    print(path, size)

make(180, 'icon-180.png')
make(512, 'icon-512.png')
