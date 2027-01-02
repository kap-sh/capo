"""Generated from Smithy shape ``com.amazonaws.memorydb#ListAllowedNodeTypeUpdatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.node_type_list


class ListAllowedNodeTypeUpdatesResponse(TypedDict, closed=True):
    scale_up_node_types: NotRequired["capo_memorydb.types.node_type_list.NodeTypeList"]
    """<p>A list node types which you can use to scale up your cluster.</p>"""
    scale_down_node_types: NotRequired[
        "capo_memorydb.types.node_type_list.NodeTypeList"
    ]
    """<p>A list node types which you can use to scale down your cluster.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAllowedNodeTypeUpdatesResponse:
    out: ListAllowedNodeTypeUpdatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ScaleUpNodeTypes") is not None:
        import capo_memorydb.types.node_type_list

        out["scale_up_node_types"] = (
            capo_memorydb.types.node_type_list._deserialize_aws_json_1_1(
                data["ScaleUpNodeTypes"]
            )
        )
    if data.get("ScaleDownNodeTypes") is not None:
        import capo_memorydb.types.node_type_list

        out["scale_down_node_types"] = (
            capo_memorydb.types.node_type_list._deserialize_aws_json_1_1(
                data["ScaleDownNodeTypes"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListAllowedNodeTypeUpdatesResponse:
    out: ListAllowedNodeTypeUpdatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ScaleUpNodeTypes") is not None:
        import capo_memorydb.types.node_type_list

        out["scale_up_node_types"] = (
            capo_memorydb.types.node_type_list._deserialize_cbor(
                data["ScaleUpNodeTypes"]
            )
        )
    if data.get("ScaleDownNodeTypes") is not None:
        import capo_memorydb.types.node_type_list

        out["scale_down_node_types"] = (
            capo_memorydb.types.node_type_list._deserialize_cbor(
                data["ScaleDownNodeTypes"]
            )
        )
    return out
