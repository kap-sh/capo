"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#NodeFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.context_graph_id
    import capo_cloudwatchomni.types.context_graph_name
    import capo_cloudwatchomni.types.key_filter_list
    import capo_cloudwatchomni.types.node_category_set
    import capo_cloudwatchomni.types.node_type
    import capo_cloudwatchomni.types.source_set
    import capo_cloudwatchomni.types.string_set


class NodeFilters(TypedDict, closed=True):
    node_id: NotRequired["capo_cloudwatchomni.types.context_graph_id.ContextGraphId"]
    """Match only the node with this identifier."""
    node_type: NotRequired["capo_cloudwatchomni.types.node_type.NodeType"]
    """Match only nodes of this type."""
    name: NotRequired["capo_cloudwatchomni.types.context_graph_name.ContextGraphName"]
    """Match only nodes with this name."""
    tags: NotRequired["capo_cloudwatchomni.types.key_filter_list.KeyFilterList"]
    """Match nodes by the tags on the underlying resource."""
    telemetry_attributes: NotRequired[
        "capo_cloudwatchomni.types.key_filter_list.KeyFilterList"
    ]
    """Match nodes by their OpenTelemetry (OTel) telemetry attributes."""
    region: NotRequired["capo_cloudwatchomni.types.string_set.StringSet"]
    """Match nodes in any of these regions."""
    cloud_provider: NotRequired["capo_cloudwatchomni.types.string_set.StringSet"]
    """Match nodes on any of these cloud providers."""
    source_account_id: NotRequired["capo_cloudwatchomni.types.string_set.StringSet"]
    """Match nodes discovered from telemetry produced by any of these accounts."""
    namespace: NotRequired["capo_cloudwatchomni.types.string_set.StringSet"]
    """Match nodes in any of these logical service groupings."""
    category: NotRequired["capo_cloudwatchomni.types.node_category_set.NodeCategorySet"]
    """Match nodes of any of these categories."""
    stage: NotRequired["capo_cloudwatchomni.types.string_set.StringSet"]
    """Match nodes observed in any of these deployment environments."""
    sources: NotRequired["capo_cloudwatchomni.types.source_set.SourceSet"]
    """Match nodes contributed by any of these discovery sources."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: NodeFilters) -> dict:
    out: dict = {}
    if "node_id" in value:
        out["nodeId"] = value["node_id"]
    if "node_type" in value:
        import capo_cloudwatchomni.types.node_type

        out["nodeType"] = capo_cloudwatchomni.types.node_type._serialize_cbor(
            value["node_type"]
        )
    if "name" in value:
        out["name"] = value["name"]
    if "tags" in value:
        import capo_cloudwatchomni.types.key_filter_list

        out["tags"] = capo_cloudwatchomni.types.key_filter_list._serialize_cbor(
            value["tags"]
        )
    if "telemetry_attributes" in value:
        import capo_cloudwatchomni.types.key_filter_list

        out["telemetryAttributes"] = (
            capo_cloudwatchomni.types.key_filter_list._serialize_cbor(
                value["telemetry_attributes"]
            )
        )
    if "region" in value:
        import capo_cloudwatchomni.types.string_set

        out["region"] = capo_cloudwatchomni.types.string_set._serialize_cbor(
            value["region"]
        )
    if "cloud_provider" in value:
        import capo_cloudwatchomni.types.string_set

        out["cloudProvider"] = capo_cloudwatchomni.types.string_set._serialize_cbor(
            value["cloud_provider"]
        )
    if "source_account_id" in value:
        import capo_cloudwatchomni.types.string_set

        out["sourceAccountId"] = capo_cloudwatchomni.types.string_set._serialize_cbor(
            value["source_account_id"]
        )
    if "namespace" in value:
        import capo_cloudwatchomni.types.string_set

        out["namespace"] = capo_cloudwatchomni.types.string_set._serialize_cbor(
            value["namespace"]
        )
    if "category" in value:
        import capo_cloudwatchomni.types.node_category_set

        out["category"] = capo_cloudwatchomni.types.node_category_set._serialize_cbor(
            value["category"]
        )
    if "stage" in value:
        import capo_cloudwatchomni.types.string_set

        out["stage"] = capo_cloudwatchomni.types.string_set._serialize_cbor(
            value["stage"]
        )
    if "sources" in value:
        import capo_cloudwatchomni.types.source_set

        out["sources"] = capo_cloudwatchomni.types.source_set._serialize_cbor(
            value["sources"]
        )
    return out
