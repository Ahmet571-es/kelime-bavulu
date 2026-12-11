#!/usr/bin/env python3
"""Simgeler ve bağlantı önizleme kapağı (Aşama 2, 11 Aralık 2026).
Çıktı (depo kökü): icon-192.png, icon-512.png, apple-touch-icon.png (180), kapak.jpg (1200×630, WhatsApp önizlemesi).
Çizim özgündür: lacivert zemin üstünde turuncu bir bavul. Yazı tipi: Inter (sistemde kurulu)."""
import os, math, cairocffi as cairo
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAVY = (0x1f / 255, 0x3a / 255, 0x5f / 255); ORANGE = (0xe8 / 255, 0x91 / 255, 0x3a / 255); DARK = (0xc9 / 255, 0x6f / 255, 0x1c / 255)
CREAM = (0xf5 / 255, 0xef / 255, 0xe4 / 255); INK = (0x1d / 255, 0x24 / 255, 0x33 / 255); WHITE = (1, 1, 1)

def rr(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); c.close_path()

def suitcase(c, cx, cy, s, outline=NAVY):
    """s: bavul genişliği. Kulp, gövde, iki kayış, ortada etiket (üstünde "ABC" yerine üç çizgi)."""
    w, h = s, s * .72; x, y = cx - w / 2, cy - h / 2 + s * .08
    lw = s * .055
    c.set_line_width(lw); c.set_source_rgb(*outline)
    rr(c, cx - s * .2, y - s * .2, s * .4, s * .26, s * .07); c.stroke()
    rr(c, x, y, w, h, s * .12); c.set_source_rgb(*ORANGE); c.fill_preserve(); c.set_source_rgb(*outline); c.stroke()
    c.set_source_rgb(*DARK); c.rectangle(x + w * .24 - lw / 2, y + lw / 2, lw * 1.2, h - lw); c.fill(); c.rectangle(x + w * .76 - lw * .7, y + lw / 2, lw * 1.2, h - lw); c.fill()
    c.set_source_rgb(*outline); c.set_line_width(lw * .8)
    for fx in (.24, .76): c.move_to(x + w * fx, y + lw / 2); c.line_to(x + w * fx, y + h - lw / 2); c.stroke()
    tw, th = w * .3, h * .3; tx, ty = cx - tw / 2, cy - th / 2 + s * .08
    rr(c, tx, ty, tw, th, s * .03); c.set_source_rgb(*WHITE); c.fill_preserve(); c.set_source_rgb(*DARK); c.set_line_width(lw * .6); c.stroke()
    c.set_source_rgb(*NAVY); c.set_line_width(lw * .5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, f in enumerate((.32, .5, .68)):
        c.move_to(tx + tw * .2, ty + th * f); c.line_to(tx + tw * (.8 if i < 2 else .55), ty + th * f); c.stroke()

def icon(n, path, pad=.0):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, n, n); c = cairo.Context(sf)
    c.set_source_rgb(*NAVY); c.rectangle(0, 0, n, n); c.fill()      # maskable: tam dolu zemin, çizim güvenli alanın (%80) içinde
    suitcase(c, n / 2, n / 2 - n * .04, n * .56, outline=WHITE)
    sf.write_to_png(path)

def cover(path):
    W, H = 1200, 630
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(sf)
    c.set_source_rgb(*CREAM); c.rectangle(0, 0, W, H); c.fill()
    c.set_source_rgb(*NAVY); c.rectangle(0, 0, 430, H); c.fill()
    suitcase(c, 215, 300, 250, outline=WHITE)
    c.set_source_rgb(*ORANGE); c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(44)
    t = '450 kelime'; e = c.text_extents(t); c.move_to(215 - e[4] / 2, 520); c.show_text(t)
    c.set_source_rgb(*NAVY); c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(78)
    c.move_to(490, 200); c.show_text('Kelime Bavulu')
    c.set_source_rgb(*INK); c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(34)
    for i, line in enumerate(['Konuşmada en çok kullanılan', '450 İngilizce kelime']):
        c.move_to(492, 268 + i * 46); c.show_text(line)
    chips = ['Sesli', 'Türkçe okunuşlu', 'Aralıklı tekrar', 'İnternetsiz de çalışır']
    c.set_font_size(26); x, y = 492, 420
    for ch in chips:
        e = c.text_extents(ch); w = e[4] + 36
        if x + w > W - 40: x = 492; y += 62
        rr(c, x, y - 34, w, 48, 24); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*ORANGE); c.set_line_width(2.5); c.stroke()
        c.set_source_rgb(*NAVY); c.move_to(x + 18, y); c.show_text(ch); x += w + 14
    sf.write_to_png('/tmp/_kapak.png')
    Image.open('/tmp/_kapak.png').convert('RGB').save(path, quality=88)

if __name__ == '__main__':
    icon(192, ROOT + '/icon-192.png'); icon(512, ROOT + '/icon-512.png'); icon(180, ROOT + '/apple-touch-icon.png')
    cover(ROOT + '/kapak.jpg')
    print('simgeler ve kapak yazıldı')
