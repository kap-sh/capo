"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#DocumentContentBlock``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import DeserializationError, SerializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember


class DocumentContentBlockTextMember(TypedDict, closed=True):
    text: "str"


DocumentContentBlock: TypeAlias = DocumentContentBlockTextMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: DocumentContentBlock) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DocumentContentBlock: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "text" in value:
        return {"text": value["text"]}
    else:
        raise SerializationError("DocumentContentBlock: no variant present")


def _deserialize_json(data: dict) -> DocumentContentBlock:
    if data.get("text") is not None:
        return {"text": data["text"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("DocumentContentBlock: no recognized variant key")
