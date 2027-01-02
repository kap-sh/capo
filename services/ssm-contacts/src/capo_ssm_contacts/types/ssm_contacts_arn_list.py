"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#SsmContactsArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.ssm_contacts_arn

SsmContactsArnList: TypeAlias = list[
    "capo_ssm_contacts.types.ssm_contacts_arn.SsmContactsArn"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SsmContactsArnList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> SsmContactsArnList:
    return [item for item in data if item is not None]
