"""Generated from Smithy shape ``com.amazonaws.coda#ListCapabilityGrantsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.grant_status_filter_list
    import capo_coda.types.grant_type_filter_list
    import capo_coda.types.next_token
    import capo_coda.types.string_filter_list


class ListCapabilityGrantsInput(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available.</p>"""
    next_token: NotRequired["capo_coda.types.next_token.NextToken"]
    """<p>The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails.</p>"""
    access_group_arn: NotRequired["capo_coda.types.string_filter_list.StringFilterList"]
    """<p>A filter that returns only grants associated with the specified access group. This filter accepts the <code>EQUALS</code> comparison.</p>"""
    capability_arn: NotRequired["capo_coda.types.string_filter_list.StringFilterList"]
    """<p>A filter on the capability of the grants. If you own the grants, only grants for the specified capability are returned. If you are the delegation's target account, you must specify this filter with <code>DelegationArn</code>, the capability must be in the delegation, and the grants of all of the delegation's capabilities are returned. This filter accepts the <code>EQUALS</code> comparison.</p>"""
    delegation_arn: NotRequired["capo_coda.types.string_filter_list.StringFilterList"]
    """<p>A filter that returns only grants produced by the specified delegation. This filter accepts the <code>EQUALS</code> comparison.</p>"""
    linked_account_arn: NotRequired[
        "capo_coda.types.string_filter_list.StringFilterList"
    ]
    """<p>A filter that returns only grants for the specified linked account. This filter accepts the <code>EQUALS</code> comparison.</p>"""
    status: NotRequired[
        "capo_coda.types.grant_status_filter_list.GrantStatusFilterList"
    ]
    """<p>A filter that returns only grants with the specified status. This filter accepts the <code>EQUALS</code> comparison.</p>"""
    type: NotRequired["capo_coda.types.grant_type_filter_list.GrantTypeFilterList"]
    """<p>A filter that returns only grants of the specified type. This filter accepts the <code>EQUALS</code> comparison.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListCapabilityGrantsInput) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "access_group_arn" in value:
        import capo_coda.types.string_filter_list

        out["AccessGroupArn"] = (
            capo_coda.types.string_filter_list.serialize_aws_json_1_0(
                value["access_group_arn"]
            )
        )
    if "capability_arn" in value:
        import capo_coda.types.string_filter_list

        out["CapabilityArn"] = (
            capo_coda.types.string_filter_list.serialize_aws_json_1_0(
                value["capability_arn"]
            )
        )
    if "delegation_arn" in value:
        import capo_coda.types.string_filter_list

        out["DelegationArn"] = (
            capo_coda.types.string_filter_list.serialize_aws_json_1_0(
                value["delegation_arn"]
            )
        )
    if "linked_account_arn" in value:
        import capo_coda.types.string_filter_list

        out["LinkedAccountArn"] = (
            capo_coda.types.string_filter_list.serialize_aws_json_1_0(
                value["linked_account_arn"]
            )
        )
    if "status" in value:
        import capo_coda.types.grant_status_filter_list

        out["Status"] = capo_coda.types.grant_status_filter_list.serialize_aws_json_1_0(
            value["status"]
        )
    if "type" in value:
        import capo_coda.types.grant_type_filter_list

        out["Type"] = capo_coda.types.grant_type_filter_list.serialize_aws_json_1_0(
            value["type"]
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ListCapabilityGrantsInput:
    out: ListCapabilityGrantsInput = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("AccessGroupArn") is not None:
        import capo_coda.types.string_filter_list

        out["access_group_arn"] = (
            capo_coda.types.string_filter_list.deserialize_aws_json_1_0(
                data["AccessGroupArn"]
            )
        )
    if data.get("CapabilityArn") is not None:
        import capo_coda.types.string_filter_list

        out["capability_arn"] = (
            capo_coda.types.string_filter_list.deserialize_aws_json_1_0(
                data["CapabilityArn"]
            )
        )
    if data.get("DelegationArn") is not None:
        import capo_coda.types.string_filter_list

        out["delegation_arn"] = (
            capo_coda.types.string_filter_list.deserialize_aws_json_1_0(
                data["DelegationArn"]
            )
        )
    if data.get("LinkedAccountArn") is not None:
        import capo_coda.types.string_filter_list

        out["linked_account_arn"] = (
            capo_coda.types.string_filter_list.deserialize_aws_json_1_0(
                data["LinkedAccountArn"]
            )
        )
    if data.get("Status") is not None:
        import capo_coda.types.grant_status_filter_list

        out["status"] = (
            capo_coda.types.grant_status_filter_list.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("Type") is not None:
        import capo_coda.types.grant_type_filter_list

        out["type"] = capo_coda.types.grant_type_filter_list.deserialize_aws_json_1_0(
            data["Type"]
        )
    return out
