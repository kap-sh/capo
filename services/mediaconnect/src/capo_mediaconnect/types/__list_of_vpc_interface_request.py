"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfVpcInterfaceRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.vpc_interface_request

__listOfVpcInterfaceRequest: TypeAlias = list[
    "capo_mediaconnect.types.vpc_interface_request.VpcInterfaceRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfVpcInterfaceRequest) -> list:
    import capo_mediaconnect.types.vpc_interface_request

    out: list = []
    for item in value:
        out.append(capo_mediaconnect.types.vpc_interface_request._serialize_json(item))
    return out
