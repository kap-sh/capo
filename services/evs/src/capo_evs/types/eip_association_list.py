"""Generated from Smithy shape ``com.amazonaws.evs#EipAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_evs.types.eip_association

EipAssociationList: TypeAlias = list["capo_evs.types.eip_association.EipAssociation"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EipAssociationList:
    import capo_evs.types.eip_association

    out: EipAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_evs.types.eip_association._deserialize_aws_json_1_0(item))
    return out
