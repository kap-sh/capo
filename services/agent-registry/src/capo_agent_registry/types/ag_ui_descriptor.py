"""Generated from Smithy shape ``com.amazonaws.agentregistry#AgUiDescriptor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry.types.descriptor_source


class AgUiDescriptor(TypedDict, closed=True):
    source: NotRequired["capo_agent_registry.types.descriptor_source.DescriptorSource"]
    """<p> The source location of the AG-UI protocol endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AgUiDescriptor:
    out: AgUiDescriptor = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        import capo_agent_registry.types.descriptor_source

        out["source"] = capo_agent_registry.types.descriptor_source._deserialize_json(
            data["source"]
        )
    return out
