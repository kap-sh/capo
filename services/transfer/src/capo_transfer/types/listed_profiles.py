"""Generated from Smithy shape ``com.amazonaws.transfer#ListedProfiles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.listed_profile

ListedProfiles: TypeAlias = list["capo_transfer.types.listed_profile.ListedProfile"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListedProfiles:
    import capo_transfer.types.listed_profile

    out: ListedProfiles = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transfer.types.listed_profile._deserialize_aws_json_1_1(item))
    return out
