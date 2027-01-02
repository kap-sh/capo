"""Generated from Smithy shape ``com.amazonaws.forecast#Filters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.filter

Filters: TypeAlias = list["capo_forecast.types.filter.Filter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Filters) -> list:
    import capo_forecast.types.filter

    out: list = []
    for item in value:
        out.append(capo_forecast.types.filter._serialize_aws_json_1_1(item))
    return out
