"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#RotationShifts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.rotation_shift

RotationShifts: TypeAlias = list["capo_ssm_contacts.types.rotation_shift.RotationShift"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RotationShifts:
    import capo_ssm_contacts.types.rotation_shift

    out: RotationShifts = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_contacts.types.rotation_shift._deserialize_aws_json_1_1(item)
        )
    return out
