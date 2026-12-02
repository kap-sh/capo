"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedSignatureAgentCardDescriptor``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.updated_signature_agent_card_descriptor_fields


class UpdatedSignatureAgentCardDescriptor(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_agent_registry_control.types.updated_signature_agent_card_descriptor_fields.UpdatedSignatureAgentCardDescriptorFields"
    ]
    """<p>The value to set for this field. Omit the wrapper to leave the field unchanged.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdatedSignatureAgentCardDescriptor) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_agent_registry_control.types.updated_signature_agent_card_descriptor_fields

        out["optionalValue"] = (
            capo_agent_registry_control.types.updated_signature_agent_card_descriptor_fields.serialize_json(
                value["optional_value"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdatedSignatureAgentCardDescriptor:
    out: UpdatedSignatureAgentCardDescriptor = {}  # type: ignore[typeddict-item]
    if data.get("optionalValue") is not None:
        import capo_agent_registry_control.types.updated_signature_agent_card_descriptor_fields

        out["optional_value"] = (
            capo_agent_registry_control.types.updated_signature_agent_card_descriptor_fields.deserialize_json(
                data["optionalValue"]
            )
        )
    return out


def redact_sensitive(value: UpdatedSignatureAgentCardDescriptor) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "optional_value" in value:
        import capo_agent_registry_control.types.updated_signature_agent_card_descriptor_fields

        out["optional_value"] = (
            capo_agent_registry_control.types.updated_signature_agent_card_descriptor_fields.redact_sensitive(
                value["optional_value"]
            )
        )
    return out
