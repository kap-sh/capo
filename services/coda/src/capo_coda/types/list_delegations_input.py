"""Generated from Smithy shape ``com.amazonaws.coda#ListDelegationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.delegation_direction
    import capo_coda.types.delegation_status_filter_list
    import capo_coda.types.next_token
    import capo_coda.types.renewal_status_filter_list
    import capo_coda.types.string_filter_list


class ListDelegationsInput(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available.</p>"""
    next_token: NotRequired["capo_coda.types.next_token.NextToken"]
    """<p>The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails.</p>"""
    direction: NotRequired["capo_coda.types.delegation_direction.DelegationDirection"]
    """<p>The direction of the listing. <code>OUTGOING</code> lists delegations that you offered. <code>INCOMING</code> lists delegations whose <code>TargetAccountId</code> is your account; member accounts of a targeted organization do not see the delegation. If you do not specify this parameter, the default is <code>OUTGOING</code>.</p>"""
    status: NotRequired[
        "capo_coda.types.delegation_status_filter_list.DelegationStatusFilterList"
    ]
    """<p>A filter that returns only delegations with the specified status. This filter accepts the <code>EQUALS</code> comparison.</p>"""
    renewal_status: NotRequired[
        "capo_coda.types.renewal_status_filter_list.RenewalStatusFilterList"
    ]
    """<p>A filter that returns only delegations with the specified renewal status. You can combine this filter with <code>Status</code>, which remains <code>ACCEPTED</code> throughout a renewal. This filter accepts the <code>EQUALS</code> comparison.</p>"""
    target_account_id: NotRequired[
        "capo_coda.types.string_filter_list.StringFilterList"
    ]
    """<p>A filter that returns only delegations that target the specified Amazon Web Services account. For a delegation that targets an organization or organizational units (OUs), this is the organization's management account, not a member account. If <code>Direction</code> is <code>INCOMING</code>, the request fails. This filter accepts the <code>EQUALS</code> comparison.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListDelegationsInput) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "direction" in value:
        import capo_coda.types.delegation_direction

        out["Direction"] = capo_coda.types.delegation_direction.serialize_aws_json_1_0(
            value["direction"]
        )
    if "status" in value:
        import capo_coda.types.delegation_status_filter_list

        out["Status"] = (
            capo_coda.types.delegation_status_filter_list.serialize_aws_json_1_0(
                value["status"]
            )
        )
    if "renewal_status" in value:
        import capo_coda.types.renewal_status_filter_list

        out["RenewalStatus"] = (
            capo_coda.types.renewal_status_filter_list.serialize_aws_json_1_0(
                value["renewal_status"]
            )
        )
    if "target_account_id" in value:
        import capo_coda.types.string_filter_list

        out["TargetAccountId"] = (
            capo_coda.types.string_filter_list.serialize_aws_json_1_0(
                value["target_account_id"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ListDelegationsInput:
    out: ListDelegationsInput = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Direction") is not None:
        import capo_coda.types.delegation_direction

        out["direction"] = (
            capo_coda.types.delegation_direction.deserialize_aws_json_1_0(
                data["Direction"]
            )
        )
    if data.get("Status") is not None:
        import capo_coda.types.delegation_status_filter_list

        out["status"] = (
            capo_coda.types.delegation_status_filter_list.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("RenewalStatus") is not None:
        import capo_coda.types.renewal_status_filter_list

        out["renewal_status"] = (
            capo_coda.types.renewal_status_filter_list.deserialize_aws_json_1_0(
                data["RenewalStatus"]
            )
        )
    if data.get("TargetAccountId") is not None:
        import capo_coda.types.string_filter_list

        out["target_account_id"] = (
            capo_coda.types.string_filter_list.deserialize_aws_json_1_0(
                data["TargetAccountId"]
            )
        )
    return out
