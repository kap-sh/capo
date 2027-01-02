"""Generated from Smithy shape ``com.amazonaws.transfer#ListedConnectors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.listed_connector

ListedConnectors: TypeAlias = list[
    "capo_transfer.types.listed_connector.ListedConnector"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListedConnectors:
    import capo_transfer.types.listed_connector

    out: ListedConnectors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transfer.types.listed_connector._deserialize_aws_json_1_1(item))
    return out
