"""Generated from Smithy shape ``com.amazonaws.transfer#ListedHostKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.listed_host_key

ListedHostKeys: TypeAlias = list["capo_transfer.types.listed_host_key.ListedHostKey"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListedHostKeys:
    import capo_transfer.types.listed_host_key

    out: ListedHostKeys = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transfer.types.listed_host_key._deserialize_aws_json_1_1(item))
    return out
