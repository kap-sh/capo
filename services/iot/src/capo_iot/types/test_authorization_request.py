"""Generated from Smithy shape ``com.amazonaws.iot#TestAuthorizationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.auth_infos
    import capo_iot.types.client_id
    import capo_iot.types.cognito_identity_pool_id
    import capo_iot.types.policy_names
    import capo_iot.types.principal


class TestAuthorizationRequest(TypedDict, closed=True):
    principal: NotRequired["capo_iot.types.principal.Principal"]
    """<p>The principal. Valid principals are CertificateArn (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>) and CognitoId (<i>region</i>:<i>id</i>).</p>"""
    cognito_identity_pool_id: NotRequired[
        "capo_iot.types.cognito_identity_pool_id.CognitoIdentityPoolId"
    ]
    """<p>The Cognito identity pool ID.</p>"""
    auth_infos: "capo_iot.types.auth_infos.AuthInfos"
    """<p>A list of authorization info objects. Simulating authorization will create a response for each <code>authInfo</code> object in the list.</p>"""
    client_id: NotRequired["capo_iot.types.client_id.ClientId"]
    """<p>The MQTT client ID.</p>"""
    policy_names_to_add: NotRequired["capo_iot.types.policy_names.PolicyNames"]
    """<p>When testing custom authorization, the policies specified here are treated as if they are attached to the principal being authorized.</p>"""
    policy_names_to_skip: NotRequired["capo_iot.types.policy_names.PolicyNames"]
    """<p>When testing custom authorization, the policies specified here are treated as if they are not attached to the principal being authorized.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TestAuthorizationRequest) -> dict:
    out: dict = {}
    if "principal" in value:
        out["principal"] = value["principal"]
    if "cognito_identity_pool_id" in value:
        out["cognitoIdentityPoolId"] = value["cognito_identity_pool_id"]
    import capo_iot.types.auth_infos

    out["authInfos"] = capo_iot.types.auth_infos._serialize_json(value["auth_infos"])
    if "policy_names_to_add" in value:
        import capo_iot.types.policy_names

        out["policyNamesToAdd"] = capo_iot.types.policy_names._serialize_json(
            value["policy_names_to_add"]
        )
    if "policy_names_to_skip" in value:
        import capo_iot.types.policy_names

        out["policyNamesToSkip"] = capo_iot.types.policy_names._serialize_json(
            value["policy_names_to_skip"]
        )
    return out
