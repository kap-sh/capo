"""Generated from Smithy shape ``com.amazonaws.lightsail#BundleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.bundle

BundleList: TypeAlias = list["capo_lightsail.types.bundle.Bundle"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BundleList:
    import capo_lightsail.types.bundle

    out: BundleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.bundle._deserialize_aws_json_1_1(item))
    return out
