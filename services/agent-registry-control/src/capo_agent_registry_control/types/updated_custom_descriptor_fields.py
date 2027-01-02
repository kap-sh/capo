"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedCustomDescriptorFields``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.updated_descriptor_data


class UpdatedCustomDescriptorFields(TypedDict, closed=True):
    data: NotRequired[
        "capo_agent_registry_control.types.updated_descriptor_data.UpdatedDescriptorData"
    ]
    """<p>The patch for the descriptor's data field.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedCustomDescriptorFields) -> dict:
    out: dict = {}
    if "data" in value:
        import capo_agent_registry_control.types.updated_descriptor_data

        out["data"] = (
            capo_agent_registry_control.types.updated_descriptor_data._serialize_json(
                value["data"]
            )
        )
    return out


def _redact_sensitive(value: UpdatedCustomDescriptorFields) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "data" in value:
        import capo_agent_registry_control.types.updated_descriptor_data

        out["data"] = (
            capo_agent_registry_control.types.updated_descriptor_data._redact_sensitive(
                value["data"]
            )
        )
    return out
