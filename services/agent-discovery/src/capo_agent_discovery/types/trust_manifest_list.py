"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#TrustManifestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_agent_discovery.types.trust_manifest

TrustManifestList: TypeAlias = list[
    "capo_agent_discovery.types.trust_manifest.TrustManifest"
]


# --- restJson1 ser/de ---
def serialize_json(value: TrustManifestList) -> list:
    import capo_agent_discovery.types.trust_manifest

    out: list = []
    for item in value:
        out.append(capo_agent_discovery.types.trust_manifest.serialize_json(item))
    return out


def deserialize_json(data: list) -> TrustManifestList:
    import capo_agent_discovery.types.trust_manifest

    out: TrustManifestList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_agent_discovery.types.trust_manifest.deserialize_json(item))
    return out
