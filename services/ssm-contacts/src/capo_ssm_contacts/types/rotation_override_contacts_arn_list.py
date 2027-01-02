"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#RotationOverrideContactsArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.ssm_contacts_arn

RotationOverrideContactsArnList: TypeAlias = list[
    "capo_ssm_contacts.types.ssm_contacts_arn.SsmContactsArn"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RotationOverrideContactsArnList) -> list:
    return list(value)
