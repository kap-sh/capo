"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailConverseImageSource``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import DeserializationError, SerializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember


class GuardrailConverseImageSourceBytesMember(TypedDict, closed=True):
    bytes: "bytes"


GuardrailConverseImageSource: TypeAlias = (
    GuardrailConverseImageSourceBytesMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailConverseImageSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"GuardrailConverseImageSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "bytes" in value:
        import capo_bedrock_runtime.types._prelude.blob

        return {
            "bytes": capo_bedrock_runtime.types._prelude.blob._serialize_json(
                value["bytes"]
            )
        }
    else:
        raise SerializationError("GuardrailConverseImageSource: no variant present")


def _deserialize_json(data: dict) -> GuardrailConverseImageSource:
    if data.get("bytes") is not None:
        import capo_bedrock_runtime.types._prelude.blob

        return {
            "bytes": capo_bedrock_runtime.types._prelude.blob._deserialize_json(
                data["bytes"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "GuardrailConverseImageSource: no recognized variant key"
        )
