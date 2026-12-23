"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UpdateClientMetadataURLStateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.cimd_cache_action_type
    import capo_cognito_identity_provider.types.cimd_policy_id_type
    import capo_cognito_identity_provider.types.metadata_url_type
    import capo_cognito_identity_provider.types.user_pool_id_type


class UpdateClientMetadataURLStateRequest(TypedDict, closed=True):
    user_pool_id: (
        "capo_cognito_identity_provider.types.user_pool_id_type.UserPoolIdType"
    )
    """<p>The ID of the user pool that contains the CIMD policy.</p>"""
    cimd_policy_id: (
        "capo_cognito_identity_provider.types.cimd_policy_id_type.CIMDPolicyIdType"
    )
    """<p>The ID of the CIMD policy that the URL belongs to.</p>"""
    url: "capo_cognito_identity_provider.types.metadata_url_type.MetadataURLType"
    """<p>The client metadata document URL whose cache state you want to change.</p>"""
    action: "capo_cognito_identity_provider.types.cimd_cache_action_type.CIMDCacheActionType"
    """<p>The action to take on the cached client metadata document. Valid values are as follows:</p> <ul> <li> <p> <code>REFRESH</code>: Retrieve the document from the URL again.</p> </li> <li> <p> <code>INVALIDATE</code>: Remove the cached document.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateClientMetadataURLStateRequest) -> dict:
    out: dict = {}
    out["UserPoolId"] = value["user_pool_id"]
    out["CIMDPolicyId"] = value["cimd_policy_id"]
    out["URL"] = value["url"]
    import capo_cognito_identity_provider.types.cimd_cache_action_type

    out["Action"] = (
        capo_cognito_identity_provider.types.cimd_cache_action_type.serialize_aws_json_1_1(
            value["action"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateClientMetadataURLStateRequest:
    out: UpdateClientMetadataURLStateRequest = {}  # type: ignore[typeddict-item]
    if data.get("UserPoolId") is not None:
        out["user_pool_id"] = data["UserPoolId"]
    else:
        out["user_pool_id"] = ""
    if data.get("CIMDPolicyId") is not None:
        out["cimd_policy_id"] = data["CIMDPolicyId"]
    else:
        out["cimd_policy_id"] = ""
    if data.get("URL") is not None:
        out["url"] = data["URL"]
    else:
        out["url"] = ""
    if data.get("Action") is not None:
        import capo_cognito_identity_provider.types.cimd_cache_action_type

        out["action"] = (
            capo_cognito_identity_provider.types.cimd_cache_action_type.deserialize_aws_json_1_1(
                data["Action"]
            )
        )
    else:
        import typing

        out["action"] = typing.cast(
            "capo_cognito_identity_provider.types.cimd_cache_action_type.CIMDCacheActionType",
            "",
        )
    return out
