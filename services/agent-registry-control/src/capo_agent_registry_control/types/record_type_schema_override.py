"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RecordTypeSchemaOverride``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.custom_metadata_schema_definition
    import capo_agent_registry_control.types.record_type


class RecordTypeSchemaOverride(TypedDict, closed=True):
    record_type: "capo_agent_registry_control.types.record_type.RecordType"
    """<p>The record type these fields apply to.</p>"""
    schema: "capo_agent_registry_control.types.custom_metadata_schema_definition.CustomMetadataSchemaDefinition"
    """<p>A JSON Schema with the fields for this record type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RecordTypeSchemaOverride) -> dict:
    out: dict = {}
    import capo_agent_registry_control.types.record_type

    out["recordType"] = capo_agent_registry_control.types.record_type._serialize_json(
        value["record_type"]
    )
    out["schema"] = value["schema"]
    return out


def _deserialize_json(data: dict) -> RecordTypeSchemaOverride:
    out: RecordTypeSchemaOverride = {}  # type: ignore[typeddict-item]
    if data.get("recordType") is not None:
        import capo_agent_registry_control.types.record_type

        out["record_type"] = (
            capo_agent_registry_control.types.record_type._deserialize_json(
                data["recordType"]
            )
        )
    else:
        import typing

        out["record_type"] = typing.cast(
            "capo_agent_registry_control.types.record_type.RecordType", ""
        )
    if data.get("schema") is not None:
        out["schema"] = data["schema"]
    else:
        out["schema"] = ""
    return out


def _redact_sensitive(value: RecordTypeSchemaOverride) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "schema" in value:
        out["schema"] = "*** Sensitive Data Redacted ***"
    return out
