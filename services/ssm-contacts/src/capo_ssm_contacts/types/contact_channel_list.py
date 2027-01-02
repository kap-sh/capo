"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#ContactChannelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.contact_channel

ContactChannelList: TypeAlias = list[
    "capo_ssm_contacts.types.contact_channel.ContactChannel"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContactChannelList:
    import capo_ssm_contacts.types.contact_channel

    out: ContactChannelList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_contacts.types.contact_channel._deserialize_aws_json_1_1(item)
        )
    return out
