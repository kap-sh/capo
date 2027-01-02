"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#ResolutionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.resolution_contact

ResolutionList: TypeAlias = list[
    "capo_ssm_contacts.types.resolution_contact.ResolutionContact"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResolutionList:
    import capo_ssm_contacts.types.resolution_contact

    out: ResolutionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_contacts.types.resolution_contact._deserialize_aws_json_1_1(item)
        )
    return out
