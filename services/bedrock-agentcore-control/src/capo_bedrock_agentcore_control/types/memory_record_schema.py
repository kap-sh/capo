"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#MemoryRecordSchema``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.metadata_schema_list


class MemoryRecordSchema(TypedDict, closed=True):
    metadata_schema: NotRequired[
        "capo_bedrock_agentcore_control.types.metadata_schema_list.MetadataSchemaList"
    ]
    """<p>The metadata field definitions for this strategy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MemoryRecordSchema) -> dict:
    out: dict = {}
    if "metadata_schema" in value:
        import capo_bedrock_agentcore_control.types.metadata_schema_list

        out["metadataSchema"] = (
            capo_bedrock_agentcore_control.types.metadata_schema_list._serialize_json(
                value["metadata_schema"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MemoryRecordSchema:
    out: MemoryRecordSchema = {}  # type: ignore[typeddict-item]
    if data.get("metadataSchema") is not None:
        import capo_bedrock_agentcore_control.types.metadata_schema_list

        out["metadata_schema"] = (
            capo_bedrock_agentcore_control.types.metadata_schema_list._deserialize_json(
                data["metadataSchema"]
            )
        )
    return out


def _redact_sensitive(value: MemoryRecordSchema) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "metadata_schema" in value:
        import capo_bedrock_agentcore_control.types.metadata_schema_list

        out["metadata_schema"] = (
            capo_bedrock_agentcore_control.types.metadata_schema_list._redact_sensitive(
                value["metadata_schema"]
            )
        )
    return out
