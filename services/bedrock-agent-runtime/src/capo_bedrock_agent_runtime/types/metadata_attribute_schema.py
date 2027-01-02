"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#MetadataAttributeSchema``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.attribute_type


class MetadataAttributeSchema(TypedDict, closed=True):
    key: "str"
    """<p>The attribute's key.</p>"""
    type: "capo_bedrock_agent_runtime.types.attribute_type.AttributeType"
    """<p>The attribute's type.</p>"""
    description: "str"
    """<p>The attribute's description.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MetadataAttributeSchema) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    import capo_bedrock_agent_runtime.types.attribute_type

    out["type"] = capo_bedrock_agent_runtime.types.attribute_type._serialize_json(
        value["type"]
    )
    out["description"] = value["description"]
    return out
