"""Export product prices to a file."""

import os


def export_prices(prices: dict, file_name: str) -> None:
    with open(file_name, "w") as output:
        for name, price in prices.items():
            output.write(f"{name},{price}\n")
    os.system(f"gzip {file_name}")
