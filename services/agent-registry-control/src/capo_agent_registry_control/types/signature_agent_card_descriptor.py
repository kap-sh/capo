"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#SignatureAgentCardDescriptor``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.data_schema_version
    import capo_agent_registry_control.types.descriptor_data
    import capo_agent_registry_control.types.descriptor_source
    import capo_agent_registry_control.types.signature_agent_card_additional_data


class SignatureAgentCardDescriptor(TypedDict, closed=True):
    data: NotRequired[
        "capo_agent_registry_control.types.descriptor_data.DescriptorData"
    ]
    """<p>The signature agent card content, serialized as descriptor payload data.</p>"""
    data_schema_version: NotRequired[
        "capo_agent_registry_control.types.data_schema_version.DataSchemaVersion"
    ]
    """<p>The schema version of the descriptor payload.</p>"""
    source: NotRequired[
        "capo_agent_registry_control.types.descriptor_source.DescriptorSource"
    ]
    """<p>The optional source configuration used to synchronize the signature agent card descriptor content.</p>"""
    additional_data: NotRequired[
        "capo_agent_registry_control.types.signature_agent_card_additional_data.SignatureAgentCardAdditionalData"
    ]
    """<p>Additional data associated with the signature agent card descriptor, such as the bot category.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SignatureAgentCardDescriptor) -> dict:
    out: dict = {}
    if "data" in value:
        out["data"] = value["data"]
    if "data_schema_version" in value:
        out["dataSchemaVersion"] = value["data_schema_version"]
    if "source" in value:
        import capo_agent_registry_control.types.descriptor_source

        out["source"] = (
            capo_agent_registry_control.types.descriptor_source._serialize_json(
                value["source"]
            )
        )
    if "additional_data" in value:
        import capo_agent_registry_control.types.signature_agent_card_additional_data

        out["additionalData"] = (
            capo_agent_registry_control.types.signature_agent_card_additional_data._serialize_json(
                value["additional_data"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SignatureAgentCardDescriptor:
    out: SignatureAgentCardDescriptor = {}  # type: ignore[typeddict-item]
    if data.get("data") is not None:
        out["data"] = data["data"]
    if data.get("dataSchemaVersion") is not None:
        out["data_schema_version"] = data["dataSchemaVersion"]
    if data.get("source") is not None:
        import capo_agent_registry_control.types.descriptor_source

        out["source"] = (
            capo_agent_registry_control.types.descriptor_source._deserialize_json(
                data["source"]
            )
        )
    if data.get("additionalData") is not None:
        import capo_agent_registry_control.types.signature_agent_card_additional_data

        out["additional_data"] = (
            capo_agent_registry_control.types.signature_agent_card_additional_data._deserialize_json(
                data["additionalData"]
            )
        )
    return out


def _redact_sensitive(value: SignatureAgentCardDescriptor) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "data" in value:
        out["data"] = "*** Sensitive Data Redacted ***"
    if "source" in value:
        import capo_agent_registry_control.types.descriptor_source

        out["source"] = (
            capo_agent_registry_control.types.descriptor_source._redact_sensitive(
                value["source"]
            )
        )
    return out
