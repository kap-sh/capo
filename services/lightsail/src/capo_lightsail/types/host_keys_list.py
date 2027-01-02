"""Generated from Smithy shape ``com.amazonaws.lightsail#HostKeysList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.host_key_attributes

HostKeysList: TypeAlias = list[
    "capo_lightsail.types.host_key_attributes.HostKeyAttributes"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> HostKeysList:
    import capo_lightsail.types.host_key_attributes

    out: HostKeysList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.host_key_attributes._deserialize_aws_json_1_1(item)
        )
    return out
