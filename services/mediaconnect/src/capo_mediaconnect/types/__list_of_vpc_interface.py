"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfVpcInterface``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.vpc_interface

__listOfVpcInterface: TypeAlias = list[
    "capo_mediaconnect.types.vpc_interface.VpcInterface"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfVpcInterface:
    import capo_mediaconnect.types.vpc_interface

    out: __listOfVpcInterface = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.vpc_interface._deserialize_json(item))
    return out
