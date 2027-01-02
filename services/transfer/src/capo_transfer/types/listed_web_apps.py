"""Generated from Smithy shape ``com.amazonaws.transfer#ListedWebApps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.listed_web_app

ListedWebApps: TypeAlias = list["capo_transfer.types.listed_web_app.ListedWebApp"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListedWebApps:
    import capo_transfer.types.listed_web_app

    out: ListedWebApps = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transfer.types.listed_web_app._deserialize_aws_json_1_1(item))
    return out
