"""Generated from Smithy shape ``com.amazonaws.ssm#InstancePropertyFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.instance_property_filter

InstancePropertyFilterList: TypeAlias = list[
    "capo_ssm.types.instance_property_filter.InstancePropertyFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstancePropertyFilterList) -> list:
    import capo_ssm.types.instance_property_filter

    out: list = []
    for item in value:
        out.append(
            capo_ssm.types.instance_property_filter._serialize_aws_json_1_1(item)
        )
    return out
