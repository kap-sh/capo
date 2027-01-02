"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#GetContextGraphInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.edge_filters
    import capo_cloudwatchomni.types.node_filters
    import capo_cloudwatchomni.types.pagination_token


class GetContextGraphInput(TypedDict, closed=True):
    node_filters: NotRequired["capo_cloudwatchomni.types.node_filters.NodeFilters"]
    """Criteria restricting which nodes are returned."""
    edge_filters: NotRequired["capo_cloudwatchomni.types.edge_filters.EdgeFilters"]
    """Criteria restricting which edges are returned."""
    start_time: "datetime.datetime"
    """Start of the time range (UTC), inclusive."""
    end_time: "datetime.datetime"
    """End of the time range (UTC), inclusive."""
    depth: NotRequired["int"]
    """How many hops to traverse out from the nodes matched by nodeFilters. 0 returns only the matched nodes themselves."""
    max_results: NotRequired["int"]
    """The maximum number of nodes to return in a single page."""
    max_edges_per_node: NotRequired["int"]
    """The maximum number of edges to return per node, bounding the fan-out of a densely connected node."""
    include_metadata: NotRequired["bool"]
    """Whether to return the metadata block, semantics included, on each node and edge. Off by default because it costs an extra lookup per returned node."""
    next_token: NotRequired[
        "capo_cloudwatchomni.types.pagination_token.PaginationToken"
    ]
    """Pagination token from a previous response, to retrieve the next page."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetContextGraphInput) -> dict:
    out: dict = {}
    if "node_filters" in value:
        import capo_cloudwatchomni.types.node_filters

        out["nodeFilters"] = capo_cloudwatchomni.types.node_filters._serialize_cbor(
            value["node_filters"]
        )
    if "edge_filters" in value:
        import capo_cloudwatchomni.types.edge_filters

        out["edgeFilters"] = capo_cloudwatchomni.types.edge_filters._serialize_cbor(
            value["edge_filters"]
        )
    import capo_cloudwatchomni.types._prelude.timestamp

    out["startTime"] = capo_cloudwatchomni.types._prelude.timestamp._serialize_cbor(
        value["start_time"]
    )
    import capo_cloudwatchomni.types._prelude.timestamp

    out["endTime"] = capo_cloudwatchomni.types._prelude.timestamp._serialize_cbor(
        value["end_time"]
    )
    if "depth" in value:
        out["depth"] = value["depth"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "max_edges_per_node" in value:
        out["maxEdgesPerNode"] = value["max_edges_per_node"]
    if "include_metadata" in value:
        out["includeMetadata"] = value["include_metadata"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
