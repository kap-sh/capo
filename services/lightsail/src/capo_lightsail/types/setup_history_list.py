"""Generated from Smithy shape ``com.amazonaws.lightsail#setupHistoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.setup_history

setupHistoryList: TypeAlias = list["capo_lightsail.types.setup_history.SetupHistory"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> setupHistoryList:
    import capo_lightsail.types.setup_history

    out: setupHistoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.setup_history._deserialize_aws_json_1_1(item))
    return out
