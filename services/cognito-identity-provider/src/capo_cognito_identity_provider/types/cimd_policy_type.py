"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#CIMDPolicyType``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.cache_duration_type
    import capo_cognito_identity_provider.types.cimd_policy_id_type
    import capo_cognito_identity_provider.types.cimd_policy_name_type
    import capo_cognito_identity_provider.types.client_id_type
    import capo_cognito_identity_provider.types.date_type
    import capo_cognito_identity_provider.types.url_pattern_list_type
    import capo_cognito_identity_provider.types.user_pool_id_type


class CIMDPolicyType(TypedDict, closed=True):
    user_pool_id: (
        "capo_cognito_identity_provider.types.user_pool_id_type.UserPoolIdType"
    )
    """<p>The ID of the user pool that contains the CIMD policy.</p>"""
    cimd_policy_id: (
        "capo_cognito_identity_provider.types.cimd_policy_id_type.CIMDPolicyIdType"
    )
    """<p>The ID of the CIMD policy.</p>"""
    client_id: NotRequired[
        "capo_cognito_identity_provider.types.client_id_type.ClientIdType"
    ]
    """<p>The ID of the app client that the CIMD policy is associated with. Amazon Cognito omits this value when the app client no longer exists.</p>"""
    policy_name: (
        "capo_cognito_identity_provider.types.cimd_policy_name_type.CIMDPolicyNameType"
    )
    """<p>The friendly name of the CIMD policy.</p>"""
    cache_duration: NotRequired[
        "capo_cognito_identity_provider.types.cache_duration_type.CacheDurationType"
    ]
    """<p>The length of time, in seconds, that Amazon Cognito caches a client metadata document when the document's <code>Cache-Control</code> header doesn't set a <code>max-age</code> between one day and one year. When the header sets a <code>max-age</code> in that range, Amazon Cognito uses the header value instead.</p>"""
    url_patterns: NotRequired[
        "capo_cognito_identity_provider.types.url_pattern_list_type.URLPatternListType"
    ]
    """<p>The HTTPS URL patterns that a client ID metadata document URL must match. Each pattern contains at most one <code>*</code> wildcard.</p>"""
    creation_date: NotRequired[
        "capo_cognito_identity_provider.types.date_type.DateType"
    ]
    """<p>The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java <code>Date</code> object.</p>"""
    last_modified_date: NotRequired[
        "capo_cognito_identity_provider.types.date_type.DateType"
    ]
    """<p>The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java <code>Date</code> object.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CIMDPolicyType) -> dict:
    out: dict = {}
    out["UserPoolId"] = value["user_pool_id"]
    out["CIMDPolicyId"] = value["cimd_policy_id"]
    if "client_id" in value:
        out["ClientId"] = value["client_id"]
    out["PolicyName"] = value["policy_name"]
    if "cache_duration" in value:
        out["CacheDuration"] = value["cache_duration"]
    if "url_patterns" in value:
        import capo_cognito_identity_provider.types.url_pattern_list_type

        out["URLPatterns"] = (
            capo_cognito_identity_provider.types.url_pattern_list_type.serialize_aws_json_1_1(
                value["url_patterns"]
            )
        )
    if "creation_date" in value:
        import capo_cognito_identity_provider.types.date_type

        out["CreationDate"] = (
            capo_cognito_identity_provider.types.date_type.serialize_aws_json_1_1(
                value["creation_date"]
            )
        )
    if "last_modified_date" in value:
        import capo_cognito_identity_provider.types.date_type

        out["LastModifiedDate"] = (
            capo_cognito_identity_provider.types.date_type.serialize_aws_json_1_1(
                value["last_modified_date"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CIMDPolicyType:
    out: CIMDPolicyType = {}  # type: ignore[typeddict-item]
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
    if data.get("PolicyName") is not None:
        out["policy_name"] = data["PolicyName"]
    else:
        out["policy_name"] = ""
    if data.get("CacheDuration") is not None:
        out["cache_duration"] = data["CacheDuration"]
    if data.get("URLPatterns") is not None:
        import capo_cognito_identity_provider.types.url_pattern_list_type

        out["url_patterns"] = (
            capo_cognito_identity_provider.types.url_pattern_list_type.deserialize_aws_json_1_1(
                data["URLPatterns"]
            )
        )
    if data.get("CreationDate") is not None:
        import capo_cognito_identity_provider.types.date_type

        out["creation_date"] = (
            capo_cognito_identity_provider.types.date_type.deserialize_aws_json_1_1(
                data["CreationDate"]
            )
        )
    if data.get("LastModifiedDate") is not None:
        import capo_cognito_identity_provider.types.date_type

        out["last_modified_date"] = (
            capo_cognito_identity_provider.types.date_type.deserialize_aws_json_1_1(
                data["LastModifiedDate"]
            )
        )
    return out


def redact_sensitive(value: CIMDPolicyType) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_id" in value:
        out["client_id"] = "*** Sensitive Data Redacted ***"
    return out
