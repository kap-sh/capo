"""Generated from Smithy shape ``com.amazonaws.coda#ListLinkedAccountsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.next_token
    import capo_coda.types.string_filter_list


class ListLinkedAccountsInput(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available.</p>"""
    next_token: NotRequired["capo_coda.types.next_token.NextToken"]
    """<p>The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails.</p>"""
    display_name: NotRequired["capo_coda.types.string_filter_list.StringFilterList"]
    """<p>A filter that returns only linked accounts whose display name contains the specified value (case-sensitive). The value can have up to 256 characters. This filter accepts the <code>CONTAINS</code> comparison.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListLinkedAccountsInput) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "display_name" in value:
        import capo_coda.types.string_filter_list

        out["DisplayName"] = capo_coda.types.string_filter_list.serialize_aws_json_1_0(
            value["display_name"]
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ListLinkedAccountsInput:
    out: ListLinkedAccountsInput = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("DisplayName") is not None:
        import capo_coda.types.string_filter_list

        out["display_name"] = (
            capo_coda.types.string_filter_list.deserialize_aws_json_1_0(
                data["DisplayName"]
            )
        )
    return out
