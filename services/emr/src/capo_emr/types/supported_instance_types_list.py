"""Generated from Smithy shape ``com.amazonaws.emr#SupportedInstanceTypesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.supported_instance_type

SupportedInstanceTypesList: TypeAlias = list[
    "capo_emr.types.supported_instance_type.SupportedInstanceType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SupportedInstanceTypesList:
    import capo_emr.types.supported_instance_type

    out: SupportedInstanceTypesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_emr.types.supported_instance_type._deserialize_aws_json_1_1(item)
        )
    return out
