"""Basic number helpers."""


def clamp(value: float, low: float, high: float) -> float:
    """`value` limited to the range [low, high]."""
    return max(low, min(value, high))


def is_even(n: int) -> bool:
    """True when `n` is divisible by 2."""
    return n % 2 == 0
