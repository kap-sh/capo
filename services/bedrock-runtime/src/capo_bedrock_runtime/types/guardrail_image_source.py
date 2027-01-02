"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailImageSource``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import SerializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember


class GuardrailImageSourceBytesMember(TypedDict, closed=True):
    bytes: "bytes"


GuardrailImageSource: TypeAlias = GuardrailImageSourceBytesMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailImageSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"GuardrailImageSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "bytes" in value:
        import capo_bedrock_runtime.types._prelude.blob

        return {
            "bytes": capo_bedrock_runtime.types._prelude.blob._serialize_json(
                value["bytes"]
            )
        }
    else:
        raise SerializationError("GuardrailImageSource: no variant present")
