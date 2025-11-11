from PyQt5.QtGui import QColor
import numpy as np

accuracy = 1e-7
import colorsys


def validate_float(fl):
    if fl > 1.0:
        return 1.0
    elif fl < 0.0:
        return 0.0
    else:
        return fl


def validate_int(i):
    i = int(i)
    if i > 255:
        return 255
    elif i < 0:
        return 0
    else:
        return i


class Color:
    def __init__(self, r=0, g=0, b=0, color_space='RGB'):
        self.r = r / 255
        self.g = g / 255
        self.b = b / 255
        self.color_space = color_space

    def get_qcolor(self, color_space='RGB'):
        if self.color_space == color_space:
            return QColor.fromRgbF(self.r, self.g, self.b)
        if self.color_space != 'RGB':
            self.convert_to_rgb_from(self.color_space)
        match color_space:
            # case 'RGB':
            #     return QColor.fromRgbF(self.r, self.g, self.b)
            case 'HSL':
                # H, L, S = colorsys.rgb_to_hls(self.r, self.g, self.b)  # self.get_hsl()
                H, S, L = self.rgb_to_hsl()
                self.change_r_g_b_values_float(H, S, L)
            case 'HSV':
                # H, S, V = self.rgb_to_hsv()  # colorsys.rgb_to_hsv(self.r, self.g, self.b)#self.get_hsv()
                H, S, V = self.rgb_to_hsv()
                self.change_r_g_b_values_float(H, S, V)
            case 'YCbCr.601':
                return
            case 'YCbCr.709':
                return
            case 'YCoCg':
                return
            case 'CMY':
                return

        self.color_space = color_space
        return QColor.fromRgb(int(self.r * 255), int(self.g * 255), int(self.b * 255))

    def convert_to_rgb_from(self, from_color_space):
        match from_color_space:
            case 'RGB':
                return
            case 'HSL':
                r, g, b = self.hsl_to_rgb()
                self.change_r_g_b_values_float(r, g, b)
            case 'HSV':
                r, g, b = self.hsv_to_rgb()
                self.change_r_g_b_values_float(r, g, b)
            case 'YCbCr.601':
                return
            case 'YCbCr.709':
                return
            case 'YCoCg':
                return
            case 'CMY':
                return

    def change_r_g_b_values_float(self, r, g, b):
        self.r, self.g, self.b = validate_float(r), validate_float(g), validate_float(b)

    def rgb_to_hsl(self):
        c_max = max(self.r, self.g, self.b)
        c_min = min(self.r, self.g, self.b)
        delta = np.abs(c_max - c_min)
        H = 0
        if delta < accuracy:  # delta = 0
            H = 0
        elif np.abs(c_max - self.r) < accuracy:  # c_max = r
            H = ((self.g - self.b) / delta) % 6
        elif np.abs(c_max - self.g) < accuracy:  # c_max = g
            H = (self.b - self.r) / delta + 2
        elif np.abs(c_max - self.b) < accuracy:  # c_max = b
            H = (self.r - self.g) / delta + 4

        L = (c_max + c_min) / 2

        S = 0
        if not (np.abs(delta) < accuracy):  # delta !=0
            S = delta / (1 - np.abs(2 * L - 1))
        return H / 6, S, L

    def hsl_to_rgb(self):
        H, S, L = int(self.r * 360), self.g, self.b
        C = (1 - np.abs(2 * L - 1)) * S
        X = C * (1 - np.abs((H / 60) % 2 - 1))
        M = L - C / 2
        R, G, B = 0, 0, 0
        if H < 60:
            R, G = C, X
        elif H < 120:
            R, G = X, C
        elif H < 180:
            G, B = C, X
        elif H < 240:
            G, B = X, C
        elif H < 300:
            R, B = X, C
        elif H < 360:
            R, B = C, X
        return R + M, G + M, B + M

    def rgb_to_hsv(self):
        c_max = max(self.r, self.g, self.b)
        c_min = min(self.r, self.g, self.b)
        delta = np.abs(c_max - c_min)
        H = 0
        if delta < accuracy:  # delta = 0
            H = 0
        elif np.abs(c_max - self.r) < accuracy:  # c_max = r
            H = ((self.g - self.b) / delta) % 6
        elif np.abs(c_max - self.g) < accuracy:  # c_max = g
            H = (self.b - self.r) / delta + 2
        elif np.abs(c_max - self.b) < accuracy:  # c_max = b
            H = (self.r - self.g) / delta + 4

        V = c_max

        S = 0
        if not (np.abs(c_max) < accuracy):  # delta !=0
            S = delta / c_max

        return H / 6, S, V

    def hsv_to_rgb(self):
        H, S, V = self.r * 360, self.g, self.b
        C = V * S
        X = C * (1 - np.abs((H / 60) % 2 - 1))
        R, G, B = 0, 0, 0
        M = V - C
        if H < 60:
            R, G = C, X
        elif H < 120:
            R, G = X, C
        elif H < 180:
            G, B = C, X
        elif H < 240:
            G, B = X, C
        elif H < 300:
            R, B = X, C
        elif H < 360:
            R, B = C, X

        return R + M, G + M, B + M
