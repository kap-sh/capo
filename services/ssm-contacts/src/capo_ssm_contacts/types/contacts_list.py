"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#ContactsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.contact

ContactsList: TypeAlias = list["capo_ssm_contacts.types.contact.Contact"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContactsList:
    import capo_ssm_contacts.types.contact

    out: ContactsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_contacts.types.contact._deserialize_aws_json_1_1(item))
    return out
