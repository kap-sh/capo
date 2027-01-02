"""Generated from Smithy shape ``com.amazonaws.ssm#InstanceInformationFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.instance_information_filter

InstanceInformationFilterList: TypeAlias = list[
    "capo_ssm.types.instance_information_filter.InstanceInformationFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceInformationFilterList) -> list:
    import capo_ssm.types.instance_information_filter

    out: list = []
    for item in value:
        out.append(
            capo_ssm.types.instance_information_filter._serialize_aws_json_1_1(item)
        )
    return out
