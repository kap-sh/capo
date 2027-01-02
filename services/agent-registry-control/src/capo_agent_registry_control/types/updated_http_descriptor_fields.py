"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedHttpDescriptorFields``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.updated_descriptor_source


class UpdatedHttpDescriptorFields(TypedDict, closed=True):
    source: NotRequired[
        "capo_agent_registry_control.types.updated_descriptor_source.UpdatedDescriptorSource"
    ]
    """<p>The patch for the descriptor's source field.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedHttpDescriptorFields) -> dict:
    out: dict = {}
    if "source" in value:
        import capo_agent_registry_control.types.updated_descriptor_source

        out["source"] = (
            capo_agent_registry_control.types.updated_descriptor_source._serialize_json(
                value["source"]
            )
        )
    return out


def _redact_sensitive(value: UpdatedHttpDescriptorFields) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "source" in value:
        import capo_agent_registry_control.types.updated_descriptor_source

        out["source"] = (
            capo_agent_registry_control.types.updated_descriptor_source._redact_sensitive(
                value["source"]
            )
        )
    return out
