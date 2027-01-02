"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedMcpServerDescriptorFields``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.updated_data_schema_version
    import capo_agent_registry_control.types.updated_descriptor_data
    import capo_agent_registry_control.types.updated_descriptor_source
    import capo_agent_registry_control.types.updated_mcp_server_additional_data


class UpdatedMcpServerDescriptorFields(TypedDict, closed=True):
    data: NotRequired[
        "capo_agent_registry_control.types.updated_descriptor_data.UpdatedDescriptorData"
    ]
    """<p>The patch for the descriptor's data field.</p>"""
    data_schema_version: NotRequired[
        "capo_agent_registry_control.types.updated_data_schema_version.UpdatedDataSchemaVersion"
    ]
    """<p>The patch for the descriptor's data schema version field.</p>"""
    source: NotRequired[
        "capo_agent_registry_control.types.updated_descriptor_source.UpdatedDescriptorSource"
    ]
    """<p>The patch for the descriptor's source field.</p>"""
    additional_data: NotRequired[
        "capo_agent_registry_control.types.updated_mcp_server_additional_data.UpdatedMcpServerAdditionalData"
    ]
    """<p>The patch for the descriptor's additional data field.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedMcpServerDescriptorFields) -> dict:
    out: dict = {}
    if "data" in value:
        import capo_agent_registry_control.types.updated_descriptor_data

        out["data"] = (
            capo_agent_registry_control.types.updated_descriptor_data._serialize_json(
                value["data"]
            )
        )
    if "data_schema_version" in value:
        import capo_agent_registry_control.types.updated_data_schema_version

        out["dataSchemaVersion"] = (
            capo_agent_registry_control.types.updated_data_schema_version._serialize_json(
                value["data_schema_version"]
            )
        )
    if "source" in value:
        import capo_agent_registry_control.types.updated_descriptor_source

        out["source"] = (
            capo_agent_registry_control.types.updated_descriptor_source._serialize_json(
                value["source"]
            )
        )
    if "additional_data" in value:
        import capo_agent_registry_control.types.updated_mcp_server_additional_data

        out["additionalData"] = (
            capo_agent_registry_control.types.updated_mcp_server_additional_data._serialize_json(
                value["additional_data"]
            )
        )
    return out


def _redact_sensitive(value: UpdatedMcpServerDescriptorFields) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "data" in value:
        import capo_agent_registry_control.types.updated_descriptor_data

        out["data"] = (
            capo_agent_registry_control.types.updated_descriptor_data._redact_sensitive(
                value["data"]
            )
        )
    if "source" in value:
        import capo_agent_registry_control.types.updated_descriptor_source

        out["source"] = (
            capo_agent_registry_control.types.updated_descriptor_source._redact_sensitive(
                value["source"]
            )
        )
    if "additional_data" in value:
        import capo_agent_registry_control.types.updated_mcp_server_additional_data

        out["additional_data"] = (
            capo_agent_registry_control.types.updated_mcp_server_additional_data._redact_sensitive(
                value["additional_data"]
            )
        )
    return out
