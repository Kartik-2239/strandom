# strandom

Small Python random library built around a Mersenne Twister style generator.

## Install

```bash
uv sync
```

## Usage

```python
from strandom import strandom

strandom.seed(13)

value = strandom.random()
whole_number = strandom.random_int(1, 10)
values = strandom.random_range(5)

print(value)
# 0.7777024105738202
print(whole_number)
# 7
print(values)
# [0.2375412200349123, 0.8594340147396812, 0.8242785326613685, 0.8929826912712245, 0.9657491980429997]
```

## Available methods

- `seed(seed: int)`: reset the generator with a seed.
- `random()`: return a float in the range `[0, 1)`.
- `random_int(a, b=None)`: return an integer in an inclusive range.
- `random_range(length)`: return a list of random floats.