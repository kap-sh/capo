"""Generated from Smithy shape ``com.amazonaws.fms#ListProtocolsListsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.boolean
    import capo_fms.types.pagination_max_results
    import capo_fms.types.pagination_token


class ListProtocolsListsRequest(TypedDict, closed=True):
    default_lists: NotRequired["capo_fms.types.boolean.Boolean"]
    """<p>Specifies whether the lists to retrieve are default lists owned by Firewall Manager.</p>"""
    next_token: NotRequired["capo_fms.types.pagination_token.PaginationToken"]
    """<p>If you specify a value for <code>MaxResults</code> in your list request, and you have more objects than the maximum, Firewall Manager returns this token in the response. For all but the first request, you provide the token returned by the prior request in the request parameters, to retrieve the next batch of objects.</p>"""
    max_results: "capo_fms.types.pagination_max_results.PaginationMaxResults"
    """<p>The maximum number of objects that you want Firewall Manager to return for this request. If more objects are available, in the response, Firewall Manager provides a <code>NextToken</code> value that you can use in a subsequent call to get the next batch of objects.</p> <p>If you don't specify this, Firewall Manager returns all available objects.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListProtocolsListsRequest) -> dict:
    out: dict = {}
    if "default_lists" in value:
        out["DefaultLists"] = value["default_lists"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    out["MaxResults"] = value["max_results"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListProtocolsListsRequest) -> dict:
    out: dict = {}
    if "default_lists" in value:
        out["DefaultLists"] = value["default_lists"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    out["MaxResults"] = value["max_results"]
    return out
