"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#RotationOverrides``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.rotation_override

RotationOverrides: TypeAlias = list[
    "capo_ssm_contacts.types.rotation_override.RotationOverride"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RotationOverrides:
    import capo_ssm_contacts.types.rotation_override

    out: RotationOverrides = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_contacts.types.rotation_override._deserialize_aws_json_1_1(item)
        )
    return out
