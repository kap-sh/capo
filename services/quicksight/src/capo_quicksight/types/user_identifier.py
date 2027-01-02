"""Generated from Smithy shape ``com.amazonaws.quicksight#UserIdentifier``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import SerializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.sensitive_string


class UserIdentifierUserNameMember(TypedDict, closed=True):
    UserName: "capo_quicksight.types.sensitive_string.SensitiveString"


class UserIdentifierEmailMember(TypedDict, closed=True):
    Email: "capo_quicksight.types.sensitive_string.SensitiveString"


class UserIdentifierUserArnMember(TypedDict, closed=True):
    UserArn: "capo_quicksight.types.arn.Arn"


UserIdentifier: TypeAlias = (
    UserIdentifierUserNameMember
    | UserIdentifierEmailMember
    | UserIdentifierUserArnMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: UserIdentifier) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"UserIdentifier: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "UserName" in value:
        return {"UserName": value["UserName"]}
    elif "Email" in value:
        return {"Email": value["Email"]}
    elif "UserArn" in value:
        return {"UserArn": value["UserArn"]}
    else:
        raise SerializationError("UserIdentifier: no variant present")


def _redact_sensitive(value: UserIdentifier) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "UserName" in value:
        out["UserName"] = "*** Sensitive Data Redacted ***"
    if "Email" in value:
        out["Email"] = "*** Sensitive Data Redacted ***"
    return out
