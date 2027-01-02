"""Generated from Smithy shape ``com.amazonaws.memorydb#ListAllowedMultiRegionClusterUpdatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.node_type_list


class ListAllowedMultiRegionClusterUpdatesResponse(TypedDict, closed=True):
    scale_up_node_types: NotRequired["capo_memorydb.types.node_type_list.NodeTypeList"]
    """<p>The node types that the cluster can be scaled up to.</p>"""
    scale_down_node_types: NotRequired[
        "capo_memorydb.types.node_type_list.NodeTypeList"
    ]
    """<p>The node types that the cluster can be scaled down to.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListAllowedMultiRegionClusterUpdatesResponse:
    out: ListAllowedMultiRegionClusterUpdatesResponse = {}  # type: ignore[typeddict-item]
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
def _deserialize_cbor(data: dict) -> ListAllowedMultiRegionClusterUpdatesResponse:
    out: ListAllowedMultiRegionClusterUpdatesResponse = {}  # type: ignore[typeddict-item]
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
