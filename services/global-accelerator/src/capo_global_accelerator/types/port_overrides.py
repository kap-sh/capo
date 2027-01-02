"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#PortOverrides``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.port_override

PortOverrides: TypeAlias = list[
    "capo_global_accelerator.types.port_override.PortOverride"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PortOverrides) -> list:
    import capo_global_accelerator.types.port_override

    out: list = []
    for item in value:
        out.append(
            capo_global_accelerator.types.port_override._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> PortOverrides:
    import capo_global_accelerator.types.port_override

    out: PortOverrides = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.port_override._deserialize_aws_json_1_1(item)
        )
    return out
