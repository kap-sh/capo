"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ApiKeySecretInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_credentialbroker_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.api_key
    import capo_credentialbroker_control.types.secret_reference


class ApiKeySecretInputApiKeyMember(TypedDict, closed=True):
    apiKey: "capo_credentialbroker_control.types.api_key.ApiKey"


class ApiKeySecretInputApiKeySecretReferenceMember(TypedDict, closed=True):
    apiKeySecretReference: (
        "capo_credentialbroker_control.types.secret_reference.SecretReference"
    )


ApiKeySecretInput: TypeAlias = (
    ApiKeySecretInputApiKeyMember
    | ApiKeySecretInputApiKeySecretReferenceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: ApiKeySecretInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ApiKeySecretInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "apiKey" in value:
        return {"apiKey": value["apiKey"]}
    elif "apiKeySecretReference" in value:
        import capo_credentialbroker_control.types.secret_reference

        return {
            "apiKeySecretReference": capo_credentialbroker_control.types.secret_reference.serialize_json(
                value["apiKeySecretReference"]
            )
        }
    else:
        raise SerializationError("ApiKeySecretInput: no variant present")


def deserialize_json(data: dict) -> ApiKeySecretInput:
    if data.get("apiKey") is not None:
        return {"apiKey": data["apiKey"]}
    elif data.get("apiKeySecretReference") is not None:
        import capo_credentialbroker_control.types.secret_reference

        return {
            "apiKeySecretReference": capo_credentialbroker_control.types.secret_reference.deserialize_json(
                data["apiKeySecretReference"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ApiKeySecretInput: no recognized variant key")


def redact_sensitive(value: ApiKeySecretInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "apiKey" in value:
        out["apiKey"] = "*** Sensitive Data Redacted ***"
    return out
