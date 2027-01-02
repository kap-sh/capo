"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfNdiDiscoveryServerConfig``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.ndi_discovery_server_config

__listOfNdiDiscoveryServerConfig: TypeAlias = list[
    "capo_mediaconnect.types.ndi_discovery_server_config.NdiDiscoveryServerConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfNdiDiscoveryServerConfig) -> list:
    import capo_mediaconnect.types.ndi_discovery_server_config

    out: list = []
    for item in value:
        out.append(
            capo_mediaconnect.types.ndi_discovery_server_config._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> __listOfNdiDiscoveryServerConfig:
    import capo_mediaconnect.types.ndi_discovery_server_config

    out: __listOfNdiDiscoveryServerConfig = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.ndi_discovery_server_config._deserialize_json(item)
        )
    return out
