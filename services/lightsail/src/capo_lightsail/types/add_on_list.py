"""Generated from Smithy shape ``com.amazonaws.lightsail#AddOnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.add_on

AddOnList: TypeAlias = list["capo_lightsail.types.add_on.AddOn"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AddOnList:
    import capo_lightsail.types.add_on

    out: AddOnList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.add_on._deserialize_aws_json_1_1(item))
    return out
