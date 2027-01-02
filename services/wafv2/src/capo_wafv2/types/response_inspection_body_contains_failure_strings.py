"""Generated from Smithy shape ``com.amazonaws.wafv2#ResponseInspectionBodyContainsFailureStrings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.failure_value

ResponseInspectionBodyContainsFailureStrings: TypeAlias = list[
    "capo_wafv2.types.failure_value.FailureValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: ResponseInspectionBodyContainsFailureStrings,
) -> list:
    return list(value)


def _deserialize_aws_json_1_1(
    data: list,
) -> ResponseInspectionBodyContainsFailureStrings:
    return [item for item in data if item is not None]
