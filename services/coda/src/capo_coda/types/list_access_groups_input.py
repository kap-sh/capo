"""Generated from Smithy shape ``com.amazonaws.coda#ListAccessGroupsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.next_token
    import capo_coda.types.string_filter_list


class ListAccessGroupsInput(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available.</p>"""
    next_token: NotRequired["capo_coda.types.next_token.NextToken"]
    """<p>The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails.</p>"""
    name: NotRequired["capo_coda.types.string_filter_list.StringFilterList"]
    """<p>A filter that returns only access groups whose name contains the specified value (case-sensitive). The value can have up to 256 characters. This filter accepts the <code>CONTAINS</code> comparison.</p>"""
    capability_grant_arn: NotRequired[
        "capo_coda.types.string_filter_list.StringFilterList"
    ]
    """<p>A filter that returns only access groups that the specified capability grant is associated with. This filter accepts the <code>EQUALS</code> comparison. To list the grants associated with an access group, call ListCapabilityGrants with <code>AccessGroupArn</code>.</p>"""
    linked_account_arn: NotRequired[
        "capo_coda.types.string_filter_list.StringFilterList"
    ]
    """<p>A filter that returns only access groups that have associated grants for the specified linked account. This filter accepts the <code>EQUALS</code> comparison. To list the grants associated with an access group, call ListCapabilityGrants with <code>AccessGroupArn</code>.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListAccessGroupsInput) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "name" in value:
        import capo_coda.types.string_filter_list

        out["Name"] = capo_coda.types.string_filter_list.serialize_aws_json_1_0(
            value["name"]
        )
    if "capability_grant_arn" in value:
        import capo_coda.types.string_filter_list

        out["CapabilityGrantArn"] = (
            capo_coda.types.string_filter_list.serialize_aws_json_1_0(
                value["capability_grant_arn"]
            )
        )
    if "linked_account_arn" in value:
        import capo_coda.types.string_filter_list

        out["LinkedAccountArn"] = (
            capo_coda.types.string_filter_list.serialize_aws_json_1_0(
                value["linked_account_arn"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ListAccessGroupsInput:
    out: ListAccessGroupsInput = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Name") is not None:
        import capo_coda.types.string_filter_list

        out["name"] = capo_coda.types.string_filter_list.deserialize_aws_json_1_0(
            data["Name"]
        )
    if data.get("CapabilityGrantArn") is not None:
        import capo_coda.types.string_filter_list

        out["capability_grant_arn"] = (
            capo_coda.types.string_filter_list.deserialize_aws_json_1_0(
                data["CapabilityGrantArn"]
            )
        )
    if data.get("LinkedAccountArn") is not None:
        import capo_coda.types.string_filter_list

        out["linked_account_arn"] = (
            capo_coda.types.string_filter_list.deserialize_aws_json_1_0(
                data["LinkedAccountArn"]
            )
        )
    return out
