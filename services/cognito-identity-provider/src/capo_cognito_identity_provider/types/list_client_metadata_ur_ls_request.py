"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ListClientMetadataURLsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.cimd_policy_id_type
    import capo_cognito_identity_provider.types.pagination_key_type
    import capo_cognito_identity_provider.types.pool_query_limit_type
    import capo_cognito_identity_provider.types.user_pool_id_type


class ListClientMetadataURLsRequest(TypedDict, closed=True):
    user_pool_id: (
        "capo_cognito_identity_provider.types.user_pool_id_type.UserPoolIdType"
    )
    """<p>The ID of the user pool that contains the CIMD policy.</p>"""
    cimd_policy_id: (
        "capo_cognito_identity_provider.types.cimd_policy_id_type.CIMDPolicyIdType"
    )
    """<p>The ID of the CIMD policy whose client metadata document URLs you want to list.</p>"""
    next_token: NotRequired[
        "capo_cognito_identity_provider.types.pagination_key_type.PaginationKeyType"
    ]
    """<p>This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items.</p>"""
    max_results: NotRequired[
        "capo_cognito_identity_provider.types.pool_query_limit_type.PoolQueryLimitType"
    ]
    """<p>The maximum number of URLs that you want Amazon Cognito to return in the response.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListClientMetadataURLsRequest) -> dict:
    out: dict = {}
    out["UserPoolId"] = value["user_pool_id"]
    out["CIMDPolicyId"] = value["cimd_policy_id"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
