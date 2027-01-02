"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#MergeDeveloperIdentitiesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity.types.developer_provider_name
    import capo_cognito_identity.types.developer_user_identifier
    import capo_cognito_identity.types.identity_pool_id


class MergeDeveloperIdentitiesInput(TypedDict, closed=True):
    source_user_identifier: (
        "capo_cognito_identity.types.developer_user_identifier.DeveloperUserIdentifier"
    )
    """<p>User identifier for the source user. The value should be a <code>DeveloperUserIdentifier</code>.</p>"""
    destination_user_identifier: (
        "capo_cognito_identity.types.developer_user_identifier.DeveloperUserIdentifier"
    )
    """<p>User identifier for the destination user. The value should be a <code>DeveloperUserIdentifier</code>.</p>"""
    developer_provider_name: (
        "capo_cognito_identity.types.developer_provider_name.DeveloperProviderName"
    )
    """<p>The "domain" by which Cognito will refer to your users. This is a (pseudo) domain name that you provide while creating an identity pool. This name acts as a placeholder that allows your backend and the Cognito service to communicate about the developer provider. For the <code>DeveloperProviderName</code>, you can use letters as well as period (.), underscore (_), and dash (-).</p>"""
    identity_pool_id: "capo_cognito_identity.types.identity_pool_id.IdentityPoolId"
    """<p>An identity pool ID in the format REGION:GUID.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MergeDeveloperIdentitiesInput) -> dict:
    out: dict = {}
    out["SourceUserIdentifier"] = value["source_user_identifier"]
    out["DestinationUserIdentifier"] = value["destination_user_identifier"]
    out["DeveloperProviderName"] = value["developer_provider_name"]
    out["IdentityPoolId"] = value["identity_pool_id"]
    return out
