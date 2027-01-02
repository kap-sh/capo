"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#CreateUserPoolClientResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.user_pool_client_type


class CreateUserPoolClientResponse(TypedDict, closed=True):
    user_pool_client: NotRequired[
        "capo_cognito_identity_provider.types.user_pool_client_type.UserPoolClientType"
    ]
    """<p>The details of the new app client.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateUserPoolClientResponse:
    out: CreateUserPoolClientResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserPoolClient") is not None:
        import capo_cognito_identity_provider.types.user_pool_client_type

        out["user_pool_client"] = (
            capo_cognito_identity_provider.types.user_pool_client_type._deserialize_aws_json_1_1(
                data["UserPoolClient"]
            )
        )
    return out


def _redact_sensitive(value: CreateUserPoolClientResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "user_pool_client" in value:
        import capo_cognito_identity_provider.types.user_pool_client_type

        out["user_pool_client"] = (
            capo_cognito_identity_provider.types.user_pool_client_type._redact_sensitive(
                value["user_pool_client"]
            )
        )
    return out
