"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#TargetsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.target

TargetsList: TypeAlias = list["capo_ssm_contacts.types.target.Target"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetsList) -> list:
    import capo_ssm_contacts.types.target

    out: list = []
    for item in value:
        out.append(capo_ssm_contacts.types.target._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> TargetsList:
    import capo_ssm_contacts.types.target

    out: TargetsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_contacts.types.target._deserialize_aws_json_1_1(item))
    return out
