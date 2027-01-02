"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#DescriptorSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_discovery.types.descriptor_source_url


class DescriptorSource(TypedDict, closed=True):
    from_url: NotRequired[
        "capo_agent_discovery.types.descriptor_source_url.DescriptorSourceUrl"
    ]
    """The URL that hosts the descriptor content."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescriptorSource:
    out: DescriptorSource = {}  # type: ignore[typeddict-item]
    if data.get("fromUrl") is not None:
        import capo_agent_discovery.types.descriptor_source_url

        out["from_url"] = (
            capo_agent_discovery.types.descriptor_source_url._deserialize_json(
                data["fromUrl"]
            )
        )
    return out
