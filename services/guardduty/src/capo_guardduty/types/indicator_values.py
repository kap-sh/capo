"""Generated from Smithy shape ``com.amazonaws.guardduty#IndicatorValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.indicator_value_string

IndicatorValues: TypeAlias = list[
    "capo_guardduty.types.indicator_value_string.IndicatorValueString"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IndicatorValues:
    return [item for item in data if item is not None]
