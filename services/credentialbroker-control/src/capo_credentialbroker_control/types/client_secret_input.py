"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ClientSecretInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_credentialbroker_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_secret
    import capo_credentialbroker_control.types.secret_reference


class ClientSecretInputClientSecretMember(TypedDict, closed=True):
    clientSecret: "capo_credentialbroker_control.types.client_secret.ClientSecret"


class ClientSecretInputClientSecretReferenceMember(TypedDict, closed=True):
    clientSecretReference: (
        "capo_credentialbroker_control.types.secret_reference.SecretReference"
    )


ClientSecretInput: TypeAlias = (
    ClientSecretInputClientSecretMember
    | ClientSecretInputClientSecretReferenceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: ClientSecretInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ClientSecretInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "clientSecret" in value:
        return {"clientSecret": value["clientSecret"]}
    elif "clientSecretReference" in value:
        import capo_credentialbroker_control.types.secret_reference

        return {
            "clientSecretReference": capo_credentialbroker_control.types.secret_reference.serialize_json(
                value["clientSecretReference"]
            )
        }
    else:
        raise SerializationError("ClientSecretInput: no variant present")


def deserialize_json(data: dict) -> ClientSecretInput:
    if data.get("clientSecret") is not None:
        return {"clientSecret": data["clientSecret"]}
    elif data.get("clientSecretReference") is not None:
        import capo_credentialbroker_control.types.secret_reference

        return {
            "clientSecretReference": capo_credentialbroker_control.types.secret_reference.deserialize_json(
                data["clientSecretReference"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ClientSecretInput: no recognized variant key")


def redact_sensitive(value: ClientSecretInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "clientSecret" in value:
        out["clientSecret"] = "*** Sensitive Data Redacted ***"
    return out
