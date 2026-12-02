"""Generated from Smithy shape ``com.amazonaws.assurance#ListEnvironmentConnectionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.connection_list
    import capo_assurance.types.pagination_token


class ListEnvironmentConnectionsOutput(TypedDict, closed=True):
    items: "capo_assurance.types.connection_list.ConnectionList"
    """<p>The connections in the environment that match the filters, for this page of results.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListEnvironmentConnectionsOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.connection_list

    out["items"] = capo_assurance.types.connection_list.serialize_cbor(value["items"])
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListEnvironmentConnectionsOutput:
    out: ListEnvironmentConnectionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_assurance.types.connection_list

        out["items"] = capo_assurance.types.connection_list.deserialize_cbor(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
