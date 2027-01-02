"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AssociateTermsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.client_id_type
    import capo_cognito_identity_provider.types.terms_id_type
    import capo_cognito_identity_provider.types.user_pool_id_type


class AssociateTermsRequest(TypedDict, closed=True):
    user_pool_id: (
        "capo_cognito_identity_provider.types.user_pool_id_type.UserPoolIdType"
    )
    """<p>The ID of the user pool that contains the terms documents and the app client.</p>"""
    terms_id: "capo_cognito_identity_provider.types.terms_id_type.TermsIdType"
    """<p>The ID of the terms documents that you want the app client to display.</p>"""
    client_id: "capo_cognito_identity_provider.types.client_id_type.ClientIdType"
    """<p>The ID of the app client that you want to display the requested terms documents. Must be an app client in the requested user pool.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssociateTermsRequest) -> dict:
    out: dict = {}
    out["UserPoolId"] = value["user_pool_id"]
    out["TermsId"] = value["terms_id"]
    out["ClientId"] = value["client_id"]
    return out


def _redact_sensitive(value: AssociateTermsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_id" in value:
        out["client_id"] = "*** Sensitive Data Redacted ***"
    return out
