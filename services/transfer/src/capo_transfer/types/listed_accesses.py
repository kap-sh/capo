"""Generated from Smithy shape ``com.amazonaws.transfer#ListedAccesses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.listed_access

ListedAccesses: TypeAlias = list["capo_transfer.types.listed_access.ListedAccess"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListedAccesses:
    import capo_transfer.types.listed_access

    out: ListedAccesses = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transfer.types.listed_access._deserialize_aws_json_1_1(item))
    return out
