"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PrivateKeySource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.kms_key_source_type


class PrivateKeySourceKmsKeySourceMember(TypedDict, closed=True):
    kmsKeySource: (
        "capo_bedrock_agentcore_control.types.kms_key_source_type.KmsKeySourceType"
    )


PrivateKeySource: TypeAlias = PrivateKeySourceKmsKeySourceMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: PrivateKeySource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PrivateKeySource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "kmsKeySource" in value:
        import capo_bedrock_agentcore_control.types.kms_key_source_type

        return {
            "kmsKeySource": capo_bedrock_agentcore_control.types.kms_key_source_type._serialize_json(
                value["kmsKeySource"]
            )
        }
    else:
        raise SerializationError("PrivateKeySource: no variant present")


def _deserialize_json(data: dict) -> PrivateKeySource:
    if data.get("kmsKeySource") is not None:
        import capo_bedrock_agentcore_control.types.kms_key_source_type

        return {
            "kmsKeySource": capo_bedrock_agentcore_control.types.kms_key_source_type._deserialize_json(
                data["kmsKeySource"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PrivateKeySource: no recognized variant key")
