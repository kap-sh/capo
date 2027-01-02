"""Generated from Smithy shape ``com.amazonaws.pricing#Filters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pricing.types.filter

Filters: TypeAlias = list["capo_pricing.types.filter.Filter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Filters) -> list:
    import capo_pricing.types.filter

    out: list = []
    for item in value:
        out.append(capo_pricing.types.filter._serialize_aws_json_1_1(item))
    return out
