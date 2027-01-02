"""Generated from Smithy shape ``com.amazonaws.ssm#DescribeActivationsFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.describe_activations_filter

DescribeActivationsFilterList: TypeAlias = list[
    "capo_ssm.types.describe_activations_filter.DescribeActivationsFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeActivationsFilterList) -> list:
    import capo_ssm.types.describe_activations_filter

    out: list = []
    for item in value:
        out.append(
            capo_ssm.types.describe_activations_filter._serialize_aws_json_1_1(item)
        )
    return out
