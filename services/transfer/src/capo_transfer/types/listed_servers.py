"""Generated from Smithy shape ``com.amazonaws.transfer#ListedServers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.listed_server

ListedServers: TypeAlias = list["capo_transfer.types.listed_server.ListedServer"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListedServers:
    import capo_transfer.types.listed_server

    out: ListedServers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transfer.types.listed_server._deserialize_aws_json_1_1(item))
    return out
