"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#Listeners``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.listener

Listeners: TypeAlias = list["capo_global_accelerator.types.listener.Listener"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Listeners:
    import capo_global_accelerator.types.listener

    out: Listeners = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.listener._deserialize_aws_json_1_1(item)
        )
    return out
