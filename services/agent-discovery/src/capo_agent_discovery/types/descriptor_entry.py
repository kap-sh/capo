"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#DescriptorEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_discovery.types.descriptor_data
    import capo_agent_discovery.types.descriptor_map
    import capo_agent_discovery.types.descriptor_source
    import capo_agent_discovery.types.descriptor_type_version


class DescriptorEntry(TypedDict, closed=True):
    data: NotRequired["capo_agent_discovery.types.descriptor_data.descriptorData"]
    """Inline descriptor content (JSON string)."""
    version: NotRequired[
        "capo_agent_discovery.types.descriptor_type_version.descriptorTypeVersion"
    ]
    """Descriptor type version."""
    source: NotRequired["capo_agent_discovery.types.descriptor_source.DescriptorSource"]
    """Reference to externally-hosted descriptor content."""
    additional_data: NotRequired[
        "capo_agent_discovery.types.descriptor_map.DescriptorMap"
    ]
    """Nested sub-descriptors keyed by slot name (e.g. `tools`, `skillMd`)."""


# --- restJson1 ser/de ---
def serialize_json(value: DescriptorEntry) -> dict:
    out: dict = {}
    if "data" in value:
        out["data"] = value["data"]
    if "version" in value:
        out["version"] = value["version"]
    if "source" in value:
        import capo_agent_discovery.types.descriptor_source

        out["source"] = capo_agent_discovery.types.descriptor_source.serialize_json(
            value["source"]
        )
    if "additional_data" in value:
        import capo_agent_discovery.types.descriptor_map

        out["additionalData"] = (
            capo_agent_discovery.types.descriptor_map.serialize_json(
                value["additional_data"]
            )
        )
    return out


def deserialize_json(data: dict) -> DescriptorEntry:
    out: DescriptorEntry = {}  # type: ignore[typeddict-item]
    if data.get("data") is not None:
        out["data"] = data["data"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("source") is not None:
        import capo_agent_discovery.types.descriptor_source

        out["source"] = capo_agent_discovery.types.descriptor_source.deserialize_json(
            data["source"]
        )
    if data.get("additionalData") is not None:
        import capo_agent_discovery.types.descriptor_map

        out["additional_data"] = (
            capo_agent_discovery.types.descriptor_map.deserialize_json(
                data["additionalData"]
            )
        )
    return out
