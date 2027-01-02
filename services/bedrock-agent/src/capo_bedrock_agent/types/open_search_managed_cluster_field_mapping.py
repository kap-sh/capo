"""Generated from Smithy shape ``com.amazonaws.bedrockagent#OpenSearchManagedClusterFieldMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.field_name


class OpenSearchManagedClusterFieldMapping(TypedDict, closed=True):
    vector_field: "capo_bedrock_agent.types.field_name.FieldName"
    """<p>The name of the field in which Amazon Bedrock stores the vector embeddings for your data sources.</p>"""
    text_field: "capo_bedrock_agent.types.field_name.FieldName"
    """<p>The name of the field in which Amazon Bedrock stores the raw text from your data. The text is split according to the chunking strategy you choose.</p>"""
    metadata_field: "capo_bedrock_agent.types.field_name.FieldName"
    """<p>The name of the field in which Amazon Bedrock stores metadata about the vector store.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OpenSearchManagedClusterFieldMapping) -> dict:
    out: dict = {}
    out["vectorField"] = value["vector_field"]
    out["textField"] = value["text_field"]
    out["metadataField"] = value["metadata_field"]
    return out


def _deserialize_json(data: dict) -> OpenSearchManagedClusterFieldMapping:
    out: OpenSearchManagedClusterFieldMapping = {}  # type: ignore[typeddict-item]
    if data.get("vectorField") is not None:
        out["vector_field"] = data["vectorField"]
    else:
        out["vector_field"] = ""
    if data.get("textField") is not None:
        out["text_field"] = data["textField"]
    else:
        out["text_field"] = ""
    if data.get("metadataField") is not None:
        out["metadata_field"] = data["metadataField"]
    else:
        out["metadata_field"] = ""
    return out
