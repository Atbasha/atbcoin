COIN = 100_000_000
INITIAL_SUBSIDY = 50 * COIN
HALVING_INTERVAL = 210_000
MAX_MONEY = 21_000_000 * COIN

def block_subsidy(height: int) -> int:
    if height < 0:
        raise ValueError("Block height cannot be negative")

    halvings = height // HALVING_INTERVAL
    if halvings >= 64:
        return 0

    return INITIAL_SUBSIDY >> halvings

def format_atbc(amount: int) -> str:
    return f"{amount / COIN:.8f} ATBC"
