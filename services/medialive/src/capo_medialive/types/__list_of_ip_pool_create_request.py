"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfIpPoolCreateRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.ip_pool_create_request

__listOfIpPoolCreateRequest: TypeAlias = list[
    "capo_medialive.types.ip_pool_create_request.IpPoolCreateRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfIpPoolCreateRequest) -> list:
    import capo_medialive.types.ip_pool_create_request

    out: list = []
    for item in value:
        out.append(capo_medialive.types.ip_pool_create_request._serialize_json(item))
    return out
