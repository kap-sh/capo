"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#Accelerators``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.accelerator

Accelerators: TypeAlias = list["capo_global_accelerator.types.accelerator.Accelerator"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Accelerators:
    import capo_global_accelerator.types.accelerator

    out: Accelerators = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.accelerator._deserialize_aws_json_1_1(item)
        )
    return out
