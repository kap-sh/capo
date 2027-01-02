"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#StagesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.stage

StagesList: TypeAlias = list["capo_ssm_contacts.types.stage.Stage"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StagesList) -> list:
    import capo_ssm_contacts.types.stage

    out: list = []
    for item in value:
        out.append(capo_ssm_contacts.types.stage._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> StagesList:
    import capo_ssm_contacts.types.stage

    out: StagesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_contacts.types.stage._deserialize_aws_json_1_1(item))
    return out
