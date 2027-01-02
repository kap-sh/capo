"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeConnectionAliasesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.connection_alias_id_list
    import capo_workspaces.types.limit
    import capo_workspaces.types.non_empty_string
    import capo_workspaces.types.pagination_token


class DescribeConnectionAliasesRequest(TypedDict, closed=True):
    alias_ids: NotRequired[
        "capo_workspaces.types.connection_alias_id_list.ConnectionAliasIdList"
    ]
    """<p>The identifiers of the connection aliases to describe.</p>"""
    resource_id: NotRequired["capo_workspaces.types.non_empty_string.NonEmptyString"]
    """<p>The identifier of the directory associated with the connection alias.</p>"""
    limit: NotRequired["capo_workspaces.types.limit.Limit"]
    """<p>The maximum number of connection aliases to return.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeConnectionAliasesRequest) -> dict:
    out: dict = {}
    if "alias_ids" in value:
        import capo_workspaces.types.connection_alias_id_list

        out["AliasIds"] = (
            capo_workspaces.types.connection_alias_id_list._serialize_aws_json_1_1(
                value["alias_ids"]
            )
        )
    if "resource_id" in value:
        out["ResourceId"] = value["resource_id"]
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeConnectionAliasesRequest) -> dict:
    out: dict = {}
    if "alias_ids" in value:
        import capo_workspaces.types.connection_alias_id_list

        out["AliasIds"] = (
            capo_workspaces.types.connection_alias_id_list._serialize_cbor(
                value["alias_ids"]
            )
        )
    if "resource_id" in value:
        out["ResourceId"] = value["resource_id"]
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
