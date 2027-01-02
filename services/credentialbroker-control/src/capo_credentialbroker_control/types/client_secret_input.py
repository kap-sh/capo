"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ClientSecretInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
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
def _serialize_json(value: ClientSecretInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ClientSecretInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "clientSecret" in value:
        return {"clientSecret": value["clientSecret"]}
    elif "clientSecretReference" in value:
        import capo_credentialbroker_control.types.secret_reference

        return {
            "clientSecretReference": capo_credentialbroker_control.types.secret_reference._serialize_json(
                value["clientSecretReference"]
            )
        }
    else:
        raise SerializationError("ClientSecretInput: no variant present")


def _redact_sensitive(value: ClientSecretInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "clientSecret" in value:
        out["clientSecret"] = "*** Sensitive Data Redacted ***"
    return out
