"""Generated from Smithy shape ``com.amazonaws.apiportal#NonEmptyDiscoverySourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.discovery_source

NonEmptyDiscoverySourceList: TypeAlias = list[
    "capo_apiportal.types.discovery_source.DiscoverySource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NonEmptyDiscoverySourceList) -> list:
    import capo_apiportal.types.discovery_source

    out: list = []
    for item in value:
        out.append(capo_apiportal.types.discovery_source._serialize_json(item))
    return out
