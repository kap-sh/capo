"""Generated from Smithy shape ``com.amazonaws.emrcontainers#Credentials``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_emr_containers.errors import DeserializationError
from capo_emr_containers.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_emr_containers.types.token


class CredentialsTokenMember(TypedDict, closed=True):
    token: "capo_emr_containers.types.token.Token"


Credentials: TypeAlias = CredentialsTokenMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Credentials:
    if data.get("token") is not None:
        return {"token": data["token"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Credentials: no recognized variant key")


def _redact_sensitive(value: Credentials) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "token" in value:
        out["token"] = "*** Sensitive Data Redacted ***"
    return out
