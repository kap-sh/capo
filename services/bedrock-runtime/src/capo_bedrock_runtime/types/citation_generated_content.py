"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#CitationGeneratedContent``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import DeserializationError, SerializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember


class CitationGeneratedContentTextMember(TypedDict, closed=True):
    text: "str"


CitationGeneratedContent: TypeAlias = (
    CitationGeneratedContentTextMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CitationGeneratedContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CitationGeneratedContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "text" in value:
        return {"text": value["text"]}
    else:
        raise SerializationError("CitationGeneratedContent: no variant present")


def _deserialize_json(data: dict) -> CitationGeneratedContent:
    if data.get("text") is not None:
        return {"text": data["text"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "CitationGeneratedContent: no recognized variant key"
        )
