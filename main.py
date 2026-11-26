#!/usr/bin/env python3
"""make.fun bounty entry: Deadpan Forecasts for Cities That Do Not Exist.

Tonight's weather in Nowhereville: mostly nothing, with a chance of less.
"""

LINE = (
    "Tonight in the city of Velcro Falls: expect a 90% chance of "
    "mild confusion, light applause by dawn, and one lost umbrella "
    "that was never owned by anyone. Tomorrow: same, but louder."
)


def forecast():
    """Return the deadpan forecast."""
    return LINE


def main():
    print(forecast())


if __name__ == "__main__":
    main()
