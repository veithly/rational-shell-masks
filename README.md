# rational-shell-masks

Test an integer band against a strict rational power cutoff with integer comparisons. The callable returns a Python range, so the result can stay compact.

    >>> from rational_shell_masks import integer_band, real_band_can_activate
    >>> list(integer_band(144, 2, 1, 3))
    [6]
    >>> real_band_can_activate(3, 1, 0, 1)
    True
    >>> list(integer_band(3, 1, 0, 1))
    []

For a positive scale and an exponent between zero (inclusive) and one half (exclusive), real activation is one comparison between two integer powers. A real activation does not imply an integer witness. Both geometric endpoints are inclusive; the power cutoff is strict. Python 3.10+ and standard library only.
