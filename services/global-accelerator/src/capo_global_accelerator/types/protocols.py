"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#Protocols``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.protocol

Protocols: TypeAlias = list["capo_global_accelerator.types.protocol.Protocol"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Protocols:
    import capo_global_accelerator.types.protocol

    out: Protocols = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.protocol._deserialize_aws_json_1_1(item)
        )
    return out
