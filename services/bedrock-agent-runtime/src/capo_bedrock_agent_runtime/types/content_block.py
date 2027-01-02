"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ContentBlock``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import SerializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember


class ContentBlockTextMember(TypedDict, closed=True):
    text: "str"


ContentBlock: TypeAlias = ContentBlockTextMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: ContentBlock) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ContentBlock: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "text" in value:
        return {"text": value["text"]}
    else:
        raise SerializationError("ContentBlock: no variant present")
