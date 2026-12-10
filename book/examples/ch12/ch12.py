from decimal import Decimal

def budget(input_tokens: int, output_reserve: int, window: int) -> int:
    if min(input_tokens,output_reserve) < 0 or window <= 0:
        raise ValueError("invalid budget")
    return window-input_tokens-output_reserve

def cost(input_tokens: int, output_tokens: int,
         input_rate: Decimal, output_rate: Decimal) -> Decimal:
    if min(input_tokens,output_tokens,input_rate,output_rate) < 0:
        raise ValueError("negative usage")
    return (input_tokens*input_rate+output_tokens*output_rate)/Decimal(1000000)

if __name__ == "__main__":
    print(budget(6000,1000,8192))
    print(cost(6000,1000,Decimal("2"),Decimal("8")))
