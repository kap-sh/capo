"""Generated from Smithy shape ``com.amazonaws.emr#InstanceTypeSpecificationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.instance_type_specification

InstanceTypeSpecificationList: TypeAlias = list[
    "capo_emr.types.instance_type_specification.InstanceTypeSpecification"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceTypeSpecificationList:
    import capo_emr.types.instance_type_specification

    out: InstanceTypeSpecificationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_emr.types.instance_type_specification._deserialize_aws_json_1_1(item)
        )
    return out
