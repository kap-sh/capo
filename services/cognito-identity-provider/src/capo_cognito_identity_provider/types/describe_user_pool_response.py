"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#DescribeUserPoolResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.user_pool_type


class DescribeUserPoolResponse(TypedDict, closed=True):
    user_pool: NotRequired[
        "capo_cognito_identity_provider.types.user_pool_type.UserPoolType"
    ]
    """<p>The details of the requested user pool.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeUserPoolResponse:
    out: DescribeUserPoolResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserPool") is not None:
        import capo_cognito_identity_provider.types.user_pool_type

        out["user_pool"] = (
            capo_cognito_identity_provider.types.user_pool_type._deserialize_aws_json_1_1(
                data["UserPool"]
            )
        )
    return out
