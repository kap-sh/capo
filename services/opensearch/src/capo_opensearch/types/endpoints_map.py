"""Generated from Smithy shape ``com.amazonaws.opensearch#EndpointsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.service_url
    import capo_opensearch.types.string

EndpointsMap: TypeAlias = dict[
    "capo_opensearch.types.string.String",
    "capo_opensearch.types.service_url.ServiceUrl",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EndpointsMap:
    out: EndpointsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
