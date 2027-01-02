"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FlowInputContent``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import SerializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember


class FlowInputContentDocumentMember(TypedDict, closed=True):
    document: "object"


FlowInputContent: TypeAlias = FlowInputContentDocumentMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: FlowInputContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"FlowInputContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "document" in value:
        return {"document": value["document"]}
    else:
        raise SerializationError("FlowInputContent: no variant present")
