"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ImplicitFilterConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.bedrock_model_arn
    import capo_bedrock_agent_runtime.types.metadata_attribute_schema_list


class ImplicitFilterConfiguration(TypedDict, closed=True):
    metadata_attributes: "capo_bedrock_agent_runtime.types.metadata_attribute_schema_list.MetadataAttributeSchemaList"
    """<p>Metadata that can be used in a filter.</p>"""
    model_arn: "capo_bedrock_agent_runtime.types.bedrock_model_arn.BedrockModelArn"
    """<p>The model that generates the filter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ImplicitFilterConfiguration) -> dict:
    out: dict = {}
    import capo_bedrock_agent_runtime.types.metadata_attribute_schema_list

    out["metadataAttributes"] = (
        capo_bedrock_agent_runtime.types.metadata_attribute_schema_list._serialize_json(
            value["metadata_attributes"]
        )
    )
    out["modelArn"] = value["model_arn"]
    return out


def _redact_sensitive(value: ImplicitFilterConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "metadata_attributes" in value:
        import capo_bedrock_agent_runtime.types.metadata_attribute_schema_list

        out["metadata_attributes"] = (
            capo_bedrock_agent_runtime.types.metadata_attribute_schema_list._redact_sensitive(
                value["metadata_attributes"]
            )
        )
    return out
