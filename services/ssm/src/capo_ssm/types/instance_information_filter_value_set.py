"""Generated from Smithy shape ``com.amazonaws.ssm#InstanceInformationFilterValueSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.instance_information_filter_value

InstanceInformationFilterValueSet: TypeAlias = list[
    "capo_ssm.types.instance_information_filter_value.InstanceInformationFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceInformationFilterValueSet) -> list:
    return list(value)
