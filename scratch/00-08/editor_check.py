import math
import sys


def scale_loss(loss: float, factor: int = 2) -> float:
    return math.sqrt(loss) * factor


good_val = scale_loss(4.0, 3)
bad_val = scale_loss(4.0, 3)
print(sys.version_info.major, good_val, bad_val)
