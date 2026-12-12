# hardware_shop/pricing.py
import math


def gst_amount(amount, rate=18):
  return float(amount) * float(rate) / 100


def boxes_needed(quantity, box_size):
  if box_size <= 0:
    raise ValueError("box_size must be greater than 0.")
  if quantity <= 0:
    return 0
  return math.ceil(quantity / box_size)


def round_down_to_five(amount):
  return math.floor(float(amount) / 5) * 5