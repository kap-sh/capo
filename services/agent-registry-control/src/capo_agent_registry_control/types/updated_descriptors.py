"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedDescriptors``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.updated_descriptors_fields


class UpdatedDescriptors(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_agent_registry_control.types.updated_descriptors_fields.UpdatedDescriptorsFields"
    ]
    """<p>The value to set for this field. Omit the wrapper to leave the field unchanged.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedDescriptors) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_agent_registry_control.types.updated_descriptors_fields

        out["optionalValue"] = (
            capo_agent_registry_control.types.updated_descriptors_fields._serialize_json(
                value["optional_value"]
            )
        )
    return out


def _redact_sensitive(value: UpdatedDescriptors) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "optional_value" in value:
        import capo_agent_registry_control.types.updated_descriptors_fields

        out["optional_value"] = (
            capo_agent_registry_control.types.updated_descriptors_fields._redact_sensitive(
                value["optional_value"]
            )
        )
    return out
