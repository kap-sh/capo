"""Generated from Smithy shape ``com.amazonaws.apiportal#DiscoveryFeatureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.discovery_feature

DiscoveryFeatureList: TypeAlias = list[
    "capo_apiportal.types.discovery_feature.DiscoveryFeature"
]


# --- restJson1 ser/de ---
def serialize_json(value: DiscoveryFeatureList) -> list:
    import capo_apiportal.types.discovery_feature

    out: list = []
    for item in value:
        out.append(capo_apiportal.types.discovery_feature.serialize_json(item))
    return out


def deserialize_json(data: list) -> DiscoveryFeatureList:
    import capo_apiportal.types.discovery_feature

    out: DiscoveryFeatureList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apiportal.types.discovery_feature.deserialize_json(item))
    return out
