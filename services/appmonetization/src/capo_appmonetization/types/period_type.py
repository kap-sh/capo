"""Generated from Smithy shape ``com.amazonaws.appmonetization#PeriodType``."""

from typing import Literal, TypeAlias, cast

"""Reset/rollup period for a metric's aggregation. MONTHLY is the only period; a metric's totals follow the subscription's billing period."""
PeriodType: TypeAlias = Literal["MONTHLY",]


# --- restJson1 ser/de ---
def _serialize_json(value: PeriodType) -> str:
    return value


def _deserialize_json(data: str) -> PeriodType:
    return cast(PeriodType, data)
