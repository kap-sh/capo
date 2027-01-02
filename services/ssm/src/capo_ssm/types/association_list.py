"""Generated from Smithy shape ``com.amazonaws.ssm#AssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.association

AssociationList: TypeAlias = list["capo_ssm.types.association.Association"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssociationList:
    import capo_ssm.types.association

    out: AssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.association._deserialize_aws_json_1_1(item))
    return out
