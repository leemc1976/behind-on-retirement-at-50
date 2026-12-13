"""Calculate fictional or user-supplied retirement scenarios in USD."""

import argparse
import csv
import math
from dataclasses import dataclass
from pathlib import Path

DEFAULT_CASES = Path(__file__).resolve().with_name("example_cases.csv")


@dataclass(frozen=True)
class Scenario:
    name: str
    current_age: int
    starting_balance: float
    retirement_age: int
    monthly_contribution: float
    annual_return: float
    shock_fraction: float
    monthly_spending_after_tax: float
    monthly_income_after_tax: float

    @classmethod
    def from_row(cls, row):
        name = row["name"].strip()
        if not name:
            raise ValueError("The scenario name is required.")
        current_age = int(row["current_age"])
        retirement_age = int(row["retirement_age"])
        if not 0 <= current_age <= retirement_age <= 120:
            raise ValueError("Ages must be whole years in ascending order from 0 to 120.")
        amounts = {}
        for key in (
            "starting_balance",
            "monthly_contribution",
            "annual_return",
            "shock_fraction",
            "monthly_spending_after_tax",
            "monthly_income_after_tax",
        ):
            amount = float(row[key])
            if not math.isfinite(amount):
                raise ValueError(f"{key} must be finite.")
            if key == "annual_return":
                if amount <= -1:
                    raise ValueError("The annual return must be above -100%.")
            elif key == "shock_fraction":
                if not 0 <= amount <= 1:
                    raise ValueError("The shock fraction must be between 0 and 1.")
            elif amount < 0:
                raise ValueError(f"{key} cannot be negative.")
            amounts[key] = amount
        return cls(
            name=name, current_age=current_age, retirement_age=retirement_age, **amounts
        )


def calculate(case):
    """Convert the annual rate and apply fixed deposits at the end of each month."""
    months = 12 * (case.retirement_age - case.current_age)
    monthly_rate = math.expm1(math.log1p(case.annual_return) / 12)
    balance = case.starting_balance
    for _ in range(months):
        balance = balance * (1 + monthly_rate) + case.monthly_contribution
        if not math.isfinite(balance):
            raise ValueError("The inputs produce a balance outside the supported range.")
    monthly_gap = case.monthly_spending_after_tax - case.monthly_income_after_tax
    return {
        "months": months,
        "new_deposits": months * case.monthly_contribution,
        "ending_balance": balance,
        "balance_after_shock": balance * (1 - case.shock_fraction),
        "monthly_gap": monthly_gap,
        "annual_gap": 12 * monthly_gap,
    }


def read_cases(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        cases = []
        for row_number, row in enumerate(csv.DictReader(source), start=2):
            try:
                cases.append(Scenario.from_row(row))
            except (AttributeError, KeyError, TypeError, ValueError) as error:
                raise ValueError(f"Line {row_number} in {path.name}. {error}") from error
    if not cases:
        raise ValueError("The CSV needs at least one data row.")
    return cases


def usd(amount):
    sign = "-" if amount < 0 else ""
    return f"{sign}${abs(amount):,.2f}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "csv_file", nargs="?", type=Path, default=DEFAULT_CASES,
        help="CSV data file. The supplied example cases are the default.",
    )
    args = parser.parse_args()
    try:
        results = [(case, calculate(case)) for case in read_cases(args.csv_file)]
    except (OSError, OverflowError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    for case, result in results:
        print(case.name)
        print(f"  {result['months']} months to retirement")
        print(f"  {usd(result['new_deposits'])} in new deposits")
        print(f"  {usd(result['ending_balance'])} ending account balance")
        print(f"  {usd(result['balance_after_shock'])} after the one-time market shock")
        print(f"  {usd(result['monthly_gap'])} monthly after-tax spending gap")
        print(f"  {usd(result['annual_gap'])} annual after-tax spending gap")


if __name__ == "__main__":
    main()
