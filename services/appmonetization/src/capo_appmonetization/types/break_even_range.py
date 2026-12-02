"""Generated from Smithy shape ``com.amazonaws.appmonetization#BreakEvenRange``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.break_even_point


class BreakEvenRange(TypedDict, closed=True):
    expected: "capo_appmonetization.types.break_even_point.BreakEvenPoint"
    """Cost to serve one payer at the expected number of payers."""
    low: "capo_appmonetization.types.break_even_point.BreakEvenPoint"
    """Cost to serve one payer at one tenth the expected number of payers."""
    high: "capo_appmonetization.types.break_even_point.BreakEvenPoint"
    """Cost to serve one payer at ten times the expected number of payers."""


# --- restJson1 ser/de ---
def serialize_json(value: BreakEvenRange) -> dict:
    out: dict = {}
    import capo_appmonetization.types.break_even_point

    out["expected"] = capo_appmonetization.types.break_even_point.serialize_json(
        value["expected"]
    )
    import capo_appmonetization.types.break_even_point

    out["low"] = capo_appmonetization.types.break_even_point.serialize_json(
        value["low"]
    )
    import capo_appmonetization.types.break_even_point

    out["high"] = capo_appmonetization.types.break_even_point.serialize_json(
        value["high"]
    )
    return out


def deserialize_json(data: dict) -> BreakEvenRange:
    out: BreakEvenRange = {}  # type: ignore[typeddict-item]
    if data.get("expected") is not None:
        import capo_appmonetization.types.break_even_point

        out["expected"] = capo_appmonetization.types.break_even_point.deserialize_json(
            data["expected"]
        )
    else:
        raise DeserializationError("BreakEvenRange.expected required")
    if data.get("low") is not None:
        import capo_appmonetization.types.break_even_point

        out["low"] = capo_appmonetization.types.break_even_point.deserialize_json(
            data["low"]
        )
    else:
        raise DeserializationError("BreakEvenRange.low required")
    if data.get("high") is not None:
        import capo_appmonetization.types.break_even_point

        out["high"] = capo_appmonetization.types.break_even_point.deserialize_json(
            data["high"]
        )
    else:
        raise DeserializationError("BreakEvenRange.high required")
    return out
