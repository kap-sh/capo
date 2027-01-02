"""Generated from Smithy shape ``com.amazonaws.s3outposts#Endpoints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3outposts.types.endpoint

Endpoints: TypeAlias = list["capo_s3outposts.types.endpoint.Endpoint"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Endpoints:
    import capo_s3outposts.types.endpoint

    out: Endpoints = []
    for item in data:
        if item is None:
            continue
        out.append(capo_s3outposts.types.endpoint._deserialize_json(item))
    return out
