"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ListCIMDPoliciesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.cimd_policy_summary_list_type
    import capo_cognito_identity_provider.types.pagination_key_type


class ListCIMDPoliciesResponse(TypedDict, closed=True):
    next_token: NotRequired[
        "capo_cognito_identity_provider.types.pagination_key_type.PaginationKeyType"
    ]
    """<p>The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items.</p>"""
    cimd_policies: "capo_cognito_identity_provider.types.cimd_policy_summary_list_type.CIMDPolicySummaryListType"
    """<p>A summary of each CIMD policy in the user pool.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListCIMDPoliciesResponse) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    import capo_cognito_identity_provider.types.cimd_policy_summary_list_type

    out["CIMDPolicies"] = (
        capo_cognito_identity_provider.types.cimd_policy_summary_list_type.serialize_aws_json_1_1(
            value["cimd_policies"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> ListCIMDPoliciesResponse:
    out: ListCIMDPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("CIMDPolicies") is not None:
        import capo_cognito_identity_provider.types.cimd_policy_summary_list_type

        out["cimd_policies"] = (
            capo_cognito_identity_provider.types.cimd_policy_summary_list_type.deserialize_aws_json_1_1(
                data["CIMDPolicies"]
            )
        )
    else:
        out["cimd_policies"] = []
    return out


def redact_sensitive(value: ListCIMDPoliciesResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "cimd_policies" in value:
        import capo_cognito_identity_provider.types.cimd_policy_summary_list_type

        out["cimd_policies"] = (
            capo_cognito_identity_provider.types.cimd_policy_summary_list_type.redact_sensitive(
                value["cimd_policies"]
            )
        )
    return out
