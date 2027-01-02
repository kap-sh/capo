"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CertificateLocation``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.secrets_manager_location


class CertificateLocationSecretsManagerMember(TypedDict, closed=True):
    secretsManager: "capo_bedrock_agentcore_control.types.secrets_manager_location.SecretsManagerLocation"


CertificateLocation: TypeAlias = (
    CertificateLocationSecretsManagerMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CertificateLocation) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CertificateLocation: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "secretsManager" in value:
        import capo_bedrock_agentcore_control.types.secrets_manager_location

        return {
            "secretsManager": capo_bedrock_agentcore_control.types.secrets_manager_location._serialize_json(
                value["secretsManager"]
            )
        }
    else:
        raise SerializationError("CertificateLocation: no variant present")


def _deserialize_json(data: dict) -> CertificateLocation:
    if data.get("secretsManager") is not None:
        import capo_bedrock_agentcore_control.types.secrets_manager_location

        return {
            "secretsManager": capo_bedrock_agentcore_control.types.secrets_manager_location._deserialize_json(
                data["secretsManager"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("CertificateLocation: no recognized variant key")
