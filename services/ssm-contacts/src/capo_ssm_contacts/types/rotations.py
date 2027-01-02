"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#Rotations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.rotation

Rotations: TypeAlias = list["capo_ssm_contacts.types.rotation.Rotation"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Rotations:
    import capo_ssm_contacts.types.rotation

    out: Rotations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_contacts.types.rotation._deserialize_aws_json_1_1(item))
    return out
