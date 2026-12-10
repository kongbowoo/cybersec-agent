from decimal import Decimal

def budget(input_tokens: int, output_reserve: int, window: int) -> int:
    values = (input_tokens, output_reserve, window)
    if any(type(value) is not int for value in values):
        raise TypeError("token counts and window must be integers")
    if input_tokens < 0 or output_reserve < 0 or window <= 0:
        raise ValueError("invalid budget")
    return window - input_tokens - output_reserve

def cost(input_tokens: int, output_tokens: int,
         input_rate: Decimal, output_rate: Decimal) -> Decimal:
    if type(input_tokens) is not int or type(output_tokens) is not int:
        raise TypeError("token counts must be integers")
    if input_tokens < 0 or output_tokens < 0:
        raise ValueError("token counts cannot be negative")
    if not isinstance(input_rate, Decimal) or not isinstance(output_rate, Decimal):
        raise TypeError("rates must be Decimal values")
    if not input_rate.is_finite() or not output_rate.is_finite():
        raise ValueError("rates must be finite")
    if input_rate < 0 or output_rate < 0:
        raise ValueError("rates cannot be negative")
    return (input_tokens * input_rate + output_tokens * output_rate) / Decimal(1_000_000)

if __name__ == "__main__":
    print(budget(6000, 1000, 8192))
    print(cost(6000, 1000, Decimal("2"), Decimal("8")))
