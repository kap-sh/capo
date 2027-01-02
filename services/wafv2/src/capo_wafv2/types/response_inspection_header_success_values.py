"""Generated from Smithy shape ``com.amazonaws.wafv2#ResponseInspectionHeaderSuccessValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.success_value

ResponseInspectionHeaderSuccessValues: TypeAlias = list[
    "capo_wafv2.types.success_value.SuccessValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResponseInspectionHeaderSuccessValues) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ResponseInspectionHeaderSuccessValues:
    return [item for item in data if item is not None]
