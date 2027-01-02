"""Generated from Smithy shape ``com.amazonaws.ssm#InstanceAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.instance_association

InstanceAssociationList: TypeAlias = list[
    "capo_ssm.types.instance_association.InstanceAssociation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceAssociationList:
    import capo_ssm.types.instance_association

    out: InstanceAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.instance_association._deserialize_aws_json_1_1(item))
    return out
