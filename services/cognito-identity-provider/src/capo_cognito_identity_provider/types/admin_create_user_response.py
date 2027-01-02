"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AdminCreateUserResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.user_type


class AdminCreateUserResponse(TypedDict, closed=True):
    user: NotRequired["capo_cognito_identity_provider.types.user_type.UserType"]
    """<p>The new user's profile details.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AdminCreateUserResponse:
    out: AdminCreateUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("User") is not None:
        import capo_cognito_identity_provider.types.user_type

        out["user"] = (
            capo_cognito_identity_provider.types.user_type._deserialize_aws_json_1_1(
                data["User"]
            )
        )
    return out


def _redact_sensitive(value: AdminCreateUserResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "user" in value:
        import capo_cognito_identity_provider.types.user_type

        out["user"] = capo_cognito_identity_provider.types.user_type._redact_sensitive(
            value["user"]
        )
    return out
