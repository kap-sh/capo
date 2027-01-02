"""Generated from Smithy shape ``com.amazonaws.ssm#OpsItemEventFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.ops_item_event_filter_value

OpsItemEventFilterValues: TypeAlias = list[
    "capo_ssm.types.ops_item_event_filter_value.OpsItemEventFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpsItemEventFilterValues) -> list:
    return list(value)
