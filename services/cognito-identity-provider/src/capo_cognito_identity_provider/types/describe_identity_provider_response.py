"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#DescribeIdentityProviderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cognito_identity_provider.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.identity_provider_type


class DescribeIdentityProviderResponse(TypedDict, closed=True):
    identity_provider: "capo_cognito_identity_provider.types.identity_provider_type.IdentityProviderType"
    """<p>The details of the requested IdP.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeIdentityProviderResponse:
    out: DescribeIdentityProviderResponse = {}  # type: ignore[typeddict-item]
    if data.get("IdentityProvider") is not None:
        import capo_cognito_identity_provider.types.identity_provider_type

        out["identity_provider"] = (
            capo_cognito_identity_provider.types.identity_provider_type._deserialize_aws_json_1_1(
                data["IdentityProvider"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeIdentityProviderResponse.identity_provider required"
        )
    return out
