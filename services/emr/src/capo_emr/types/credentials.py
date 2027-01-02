"""Generated from Smithy shape ``com.amazonaws.emr#Credentials``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_emr.errors import DeserializationError
from capo_emr.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_emr.types.username_password


class CredentialsUsernamePasswordMember(TypedDict, closed=True):
    UsernamePassword: "capo_emr.types.username_password.UsernamePassword"


Credentials: TypeAlias = CredentialsUsernamePasswordMember | UnknownUnionMember


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Credentials:
    if data.get("UsernamePassword") is not None:
        import capo_emr.types.username_password

        return {
            "UsernamePassword": capo_emr.types.username_password._deserialize_aws_json_1_1(
                data["UsernamePassword"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Credentials: no recognized variant key")


def _redact_sensitive(value: Credentials) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "UsernamePassword" in value:
        out["UsernamePassword"] = "*** Sensitive Data Redacted ***"
    return out
