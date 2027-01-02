"""Generated from Smithy shape ``com.amazonaws.agentregistry#HttpDescriptor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry.types.descriptor_source


class HttpDescriptor(TypedDict, closed=True):
    source: NotRequired["capo_agent_registry.types.descriptor_source.DescriptorSource"]
    """<p> The source location of the HTTP endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HttpDescriptor:
    out: HttpDescriptor = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        import capo_agent_registry.types.descriptor_source

        out["source"] = capo_agent_registry.types.descriptor_source._deserialize_json(
            data["source"]
        )
    return out
