import random
import unittest
from rational_shell_masks import floor_root, integer_band, real_band_can_activate


class ExactMaskTests(unittest.TestCase):
    def test_roots(self):
        for x in range(30):
            for k in range(1, 18):
                t = x**k
                self.assertEqual(floor_root(t, k), x)
                if x > 0:
                    self.assertEqual(floor_root(t-1, k), x-1)

    def test_differential(self):
        rng = random.Random(552)
        for _ in range(4800):
            n = rng.randrange(1, 4500)
            den = rng.randrange(1, 33)
            num = rng.randrange((den+1)//2)
            scale = rng.randrange(1,15)
            want = [x for x in range(68)
                    if (scale*x)**2 <= n <= (2*scale*x)**2 and x**den > n**num]
            got = list(integer_band(n, scale, num, den))
            self.assertEqual(got,want)
            if got:
                self.assertTrue(real_band_can_activate(n,scale,num,den))

    def test_sharp_touching(self):
        for scale in (2,3,4,7):
            boundary = scale**32
            self.assertFalse(real_band_can_activate(boundary,scale,15,32))
            self.assertFalse(integer_band(boundary,scale,15,32))
            self.assertTrue(real_band_can_activate(boundary+1,scale,15,32))

    def test_real_is_not_integer(self):
        self.assertTrue(real_band_can_activate(3,1,0,1))
        self.assertFalse(integer_band(3,1,0,1))

    def test_validation(self):
        for f in (integer_band, real_band_can_activate):
            for args in ((0,1,0,1),(1,0,0,1),(1,2,0,0),(1,2,1,2),(1,2,-1,3)):
                with self.assertRaises(ValueError):
                    f(*args)
            with self.assertRaises(TypeError):
                f(4.0,1,0,1)
