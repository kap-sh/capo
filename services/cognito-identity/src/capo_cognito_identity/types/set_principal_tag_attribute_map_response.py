"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#SetPrincipalTagAttributeMapResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity.types.identity_pool_id
    import capo_cognito_identity.types.identity_provider_name
    import capo_cognito_identity.types.principal_tags
    import capo_cognito_identity.types.use_defaults


class SetPrincipalTagAttributeMapResponse(TypedDict, closed=True):
    identity_pool_id: NotRequired[
        "capo_cognito_identity.types.identity_pool_id.IdentityPoolId"
    ]
    """<p>The ID of the Identity Pool you want to set attribute mappings for.</p>"""
    identity_provider_name: NotRequired[
        "capo_cognito_identity.types.identity_provider_name.IdentityProviderName"
    ]
    """<p>The provider name you want to use for attribute mappings.</p>"""
    use_defaults: NotRequired["capo_cognito_identity.types.use_defaults.UseDefaults"]
    """<p>You can use this operation to select default (username and clientID) attribute mappings.</p>"""
    principal_tags: NotRequired[
        "capo_cognito_identity.types.principal_tags.PrincipalTags"
    ]
    """<p>You can use this operation to add principal tags. The <code>PrincipalTags</code>operation enables you to reference user attributes in your IAM permissions policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SetPrincipalTagAttributeMapResponse:
    out: SetPrincipalTagAttributeMapResponse = {}  # type: ignore[typeddict-item]
    if data.get("IdentityPoolId") is not None:
        out["identity_pool_id"] = data["IdentityPoolId"]
    if data.get("IdentityProviderName") is not None:
        out["identity_provider_name"] = data["IdentityProviderName"]
    if data.get("UseDefaults") is not None:
        out["use_defaults"] = data["UseDefaults"]
    if data.get("PrincipalTags") is not None:
        import capo_cognito_identity.types.principal_tags

        out["principal_tags"] = (
            capo_cognito_identity.types.principal_tags._deserialize_aws_json_1_1(
                data["PrincipalTags"]
            )
        )
    return out
