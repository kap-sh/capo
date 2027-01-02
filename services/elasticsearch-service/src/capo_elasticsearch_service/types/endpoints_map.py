"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#EndpointsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.service_url
    import capo_elasticsearch_service.types.string

EndpointsMap: TypeAlias = dict[
    "capo_elasticsearch_service.types.string.String",
    "capo_elasticsearch_service.types.service_url.ServiceUrl",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EndpointsMap:
    out: EndpointsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
