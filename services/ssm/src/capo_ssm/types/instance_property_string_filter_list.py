"""Generated from Smithy shape ``com.amazonaws.ssm#InstancePropertyStringFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.instance_property_string_filter

InstancePropertyStringFilterList: TypeAlias = list[
    "capo_ssm.types.instance_property_string_filter.InstancePropertyStringFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstancePropertyStringFilterList) -> list:
    import capo_ssm.types.instance_property_string_filter

    out: list = []
    for item in value:
        out.append(
            capo_ssm.types.instance_property_string_filter._serialize_aws_json_1_1(item)
        )
    return out
