"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UpdateCIMDPolicyRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.cache_duration_type
    import capo_cognito_identity_provider.types.cimd_policy_id_type
    import capo_cognito_identity_provider.types.cimd_policy_name_type
    import capo_cognito_identity_provider.types.client_id_type
    import capo_cognito_identity_provider.types.url_pattern_list_type
    import capo_cognito_identity_provider.types.user_pool_id_type


class UpdateCIMDPolicyRequest(TypedDict, closed=True):
    user_pool_id: (
        "capo_cognito_identity_provider.types.user_pool_id_type.UserPoolIdType"
    )
    """<p>The ID of the user pool that contains the CIMD policy.</p>"""
    cimd_policy_id: (
        "capo_cognito_identity_provider.types.cimd_policy_id_type.CIMDPolicyIdType"
    )
    """<p>The ID of the CIMD policy that you want to update.</p>"""
    client_id: "capo_cognito_identity_provider.types.client_id_type.ClientIdType"
    """<p>The ID of the app client that you want to associate with the CIMD policy.</p>"""
    policy_name: NotRequired[
        "capo_cognito_identity_provider.types.cimd_policy_name_type.CIMDPolicyNameType"
    ]
    """<p>A friendly name for the CIMD policy.</p>"""
    cache_duration: NotRequired[
        "capo_cognito_identity_provider.types.cache_duration_type.CacheDurationType"
    ]
    """<p>The length of time, in seconds, that Amazon Cognito caches a client metadata document that it retrieved from a URL that matches the policy. The value must be between 86,400 seconds (one day) and 31,556,952 seconds (one year).</p>"""
    url_patterns: (
        "capo_cognito_identity_provider.types.url_pattern_list_type.URLPatternListType"
    )
    """<p>One to five HTTPS URL patterns. Amazon Cognito accepts a client ID metadata document URL only when it matches one of these patterns. Patterns can contain the <code>*</code> wildcard character.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateCIMDPolicyRequest) -> dict:
    out: dict = {}
    out["UserPoolId"] = value["user_pool_id"]
    out["CIMDPolicyId"] = value["cimd_policy_id"]
    out["ClientId"] = value["client_id"]
    if "policy_name" in value:
        out["PolicyName"] = value["policy_name"]
    if "cache_duration" in value:
        out["CacheDuration"] = value["cache_duration"]
    import capo_cognito_identity_provider.types.url_pattern_list_type

    out["URLPatterns"] = (
        capo_cognito_identity_provider.types.url_pattern_list_type.serialize_aws_json_1_1(
            value["url_patterns"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateCIMDPolicyRequest:
    out: UpdateCIMDPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("UserPoolId") is not None:
        out["user_pool_id"] = data["UserPoolId"]
    else:
        out["user_pool_id"] = ""
    if data.get("CIMDPolicyId") is not None:
        out["cimd_policy_id"] = data["CIMDPolicyId"]
    else:
        out["cimd_policy_id"] = ""
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    else:
        out["client_id"] = ""
    if data.get("PolicyName") is not None:
        out["policy_name"] = data["PolicyName"]
    if data.get("CacheDuration") is not None:
        out["cache_duration"] = data["CacheDuration"]
    if data.get("URLPatterns") is not None:
        import capo_cognito_identity_provider.types.url_pattern_list_type

        out["url_patterns"] = (
            capo_cognito_identity_provider.types.url_pattern_list_type.deserialize_aws_json_1_1(
                data["URLPatterns"]
            )
        )
    else:
        out["url_patterns"] = []
    return out


def redact_sensitive(value: UpdateCIMDPolicyRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_id" in value:
        out["client_id"] = "*** Sensitive Data Redacted ***"
    return out
