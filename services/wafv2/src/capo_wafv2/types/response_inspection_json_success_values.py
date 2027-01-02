"""Generated from Smithy shape ``com.amazonaws.wafv2#ResponseInspectionJsonSuccessValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.success_value

ResponseInspectionJsonSuccessValues: TypeAlias = list[
    "capo_wafv2.types.success_value.SuccessValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResponseInspectionJsonSuccessValues) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ResponseInspectionJsonSuccessValues:
    return [item for item in data if item is not None]
