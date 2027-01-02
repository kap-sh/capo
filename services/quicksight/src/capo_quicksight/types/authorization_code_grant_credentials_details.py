"""Generated from Smithy shape ``com.amazonaws.quicksight#AuthorizationCodeGrantCredentialsDetails``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import SerializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.authorization_code_grant_details


class AuthorizationCodeGrantCredentialsDetailsAuthorizationCodeGrantDetailsMember(
    TypedDict, closed=True
):
    AuthorizationCodeGrantDetails: "capo_quicksight.types.authorization_code_grant_details.AuthorizationCodeGrantDetails"


AuthorizationCodeGrantCredentialsDetails: TypeAlias = (
    AuthorizationCodeGrantCredentialsDetailsAuthorizationCodeGrantDetailsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AuthorizationCodeGrantCredentialsDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AuthorizationCodeGrantCredentialsDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "AuthorizationCodeGrantDetails" in value:
        import capo_quicksight.types.authorization_code_grant_details

        return {
            "AuthorizationCodeGrantDetails": capo_quicksight.types.authorization_code_grant_details._serialize_json(
                value["AuthorizationCodeGrantDetails"]
            )
        }
    else:
        raise SerializationError(
            "AuthorizationCodeGrantCredentialsDetails: no variant present"
        )


def _redact_sensitive(
    value: AuthorizationCodeGrantCredentialsDetails,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "AuthorizationCodeGrantDetails" in value:
        import capo_quicksight.types.authorization_code_grant_details

        out["AuthorizationCodeGrantDetails"] = (
            capo_quicksight.types.authorization_code_grant_details._redact_sensitive(
                value["AuthorizationCodeGrantDetails"]
            )
        )
    return out
