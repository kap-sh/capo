"""Generated from Smithy shape ``com.amazonaws.lightsail#BlueprintList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.blueprint

BlueprintList: TypeAlias = list["capo_lightsail.types.blueprint.Blueprint"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BlueprintList:
    import capo_lightsail.types.blueprint

    out: BlueprintList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.blueprint._deserialize_aws_json_1_1(item))
    return out
