"""Generated from Smithy shape ``com.amazonaws.memorydb#DescribeACLsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.acl_list
    import capo_memorydb.types.string


class DescribeACLsResponse(TypedDict, closed=True):
    ac_ls: NotRequired["capo_memorydb.types.acl_list.ACLList"]
    """<p>The list of ACLs.</p>"""
    next_token: NotRequired["capo_memorydb.types.string.String"]
    """<p>If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeACLsResponse:
    out: DescribeACLsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ACLs") is not None:
        import capo_memorydb.types.acl_list

        out["ac_ls"] = capo_memorydb.types.acl_list._deserialize_aws_json_1_1(
            data["ACLs"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeACLsResponse:
    out: DescribeACLsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ACLs") is not None:
        import capo_memorydb.types.acl_list

        out["ac_ls"] = capo_memorydb.types.acl_list._deserialize_cbor(data["ACLs"])
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
