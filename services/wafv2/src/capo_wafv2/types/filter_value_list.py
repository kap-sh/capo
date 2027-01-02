"""Generated from Smithy shape ``com.amazonaws.wafv2#FilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.filter_value

FilterValueList: TypeAlias = list["capo_wafv2.types.filter_value.FilterValue"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterValueList) -> list:
    return list(value)
