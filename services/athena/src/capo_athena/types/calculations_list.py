"""Generated from Smithy shape ``com.amazonaws.athena#CalculationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.calculation_summary

CalculationsList: TypeAlias = list[
    "capo_athena.types.calculation_summary.CalculationSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: CalculationsList) -> list:
    import capo_athena.types.calculation_summary

    out: list = []
    for item in value:
        out.append(capo_athena.types.calculation_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> CalculationsList:
    import capo_athena.types.calculation_summary

    out: CalculationsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.calculation_summary.deserialize_json(item))
    return out
