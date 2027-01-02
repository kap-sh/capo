"""Generated from Smithy shape ``com.amazonaws.keyspaces#ListKeyspacesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_keyspaces.types.keyspace_summary_list
    import capo_keyspaces.types.next_token


class ListKeyspacesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_keyspaces.types.next_token.NextToken"]
    """<p>A token to specify where to start paginating. This is the <code>NextToken</code> from a previously truncated response.</p>"""
    keyspaces: "capo_keyspaces.types.keyspace_summary_list.KeyspaceSummaryList"
    """<p>A list of keyspaces.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListKeyspacesResponse:
    out: ListKeyspacesResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("keyspaces") is not None:
        import capo_keyspaces.types.keyspace_summary_list

        out["keyspaces"] = (
            capo_keyspaces.types.keyspace_summary_list._deserialize_aws_json_1_0(
                data["keyspaces"]
            )
        )
    else:
        out["keyspaces"] = []
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListKeyspacesResponse:
    out: ListKeyspacesResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("keyspaces") is not None:
        import capo_keyspaces.types.keyspace_summary_list

        out["keyspaces"] = capo_keyspaces.types.keyspace_summary_list._deserialize_cbor(
            data["keyspaces"]
        )
    else:
        out["keyspaces"] = []
    return out
