"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#EdgeFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.context_graph_id
    import capo_cloudwatchomni.types.edge_type
    import capo_cloudwatchomni.types.key_filter_list
    import capo_cloudwatchomni.types.source_set
    import capo_cloudwatchomni.types.string_set

EdgeFilters = TypedDict(
    "EdgeFilters",
    {
        "edge_id": NotRequired[
            "capo_cloudwatchomni.types.context_graph_id.ContextGraphId"
        ],
        "from": NotRequired[
            "capo_cloudwatchomni.types.context_graph_id.ContextGraphId"
        ],
        "to": NotRequired["capo_cloudwatchomni.types.context_graph_id.ContextGraphId"],
        "edge_type": NotRequired["capo_cloudwatchomni.types.edge_type.EdgeType"],
        "operations": NotRequired["capo_cloudwatchomni.types.string_set.StringSet"],
        "telemetry_attributes": NotRequired[
            "capo_cloudwatchomni.types.key_filter_list.KeyFilterList"
        ],
        "sources": NotRequired["capo_cloudwatchomni.types.source_set.SourceSet"],
    },
    closed=True,
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EdgeFilters) -> dict:
    out: dict = {}
    if "edge_id" in value:
        out["edgeId"] = value["edge_id"]
    if "from" in value:
        out["from"] = value["from"]
    if "to" in value:
        out["to"] = value["to"]
    if "edge_type" in value:
        import capo_cloudwatchomni.types.edge_type

        out["edgeType"] = capo_cloudwatchomni.types.edge_type._serialize_cbor(
            value["edge_type"]
        )
    if "operations" in value:
        import capo_cloudwatchomni.types.string_set

        out["operations"] = capo_cloudwatchomni.types.string_set._serialize_cbor(
            value["operations"]
        )
    if "telemetry_attributes" in value:
        import capo_cloudwatchomni.types.key_filter_list

        out["telemetryAttributes"] = (
            capo_cloudwatchomni.types.key_filter_list._serialize_cbor(
                value["telemetry_attributes"]
            )
        )
    if "sources" in value:
        import capo_cloudwatchomni.types.source_set

        out["sources"] = capo_cloudwatchomni.types.source_set._serialize_cbor(
            value["sources"]
        )
    return out
