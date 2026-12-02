"""Generated from Smithy shape ``com.amazonaws.apiportal#DiscoverySourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.discovery_source

DiscoverySourceList: TypeAlias = list[
    "capo_apiportal.types.discovery_source.DiscoverySource"
]


# --- restJson1 ser/de ---
def serialize_json(value: DiscoverySourceList) -> list:
    import capo_apiportal.types.discovery_source

    out: list = []
    for item in value:
        out.append(capo_apiportal.types.discovery_source.serialize_json(item))
    return out


def deserialize_json(data: list) -> DiscoverySourceList:
    import capo_apiportal.types.discovery_source

    out: DiscoverySourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apiportal.types.discovery_source.deserialize_json(item))
    return out
