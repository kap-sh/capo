"""Generated from Smithy shape ``com.amazonaws.pcs#CreateComputeNodeGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.compute_node_group


class CreateComputeNodeGroupResponse(TypedDict, closed=True):
    compute_node_group: NotRequired[
        "capo_pcs.types.compute_node_group.ComputeNodeGroup"
    ]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateComputeNodeGroupResponse:
    out: CreateComputeNodeGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("computeNodeGroup") is not None:
        import capo_pcs.types.compute_node_group

        out["compute_node_group"] = (
            capo_pcs.types.compute_node_group._deserialize_aws_json_1_0(
                data["computeNodeGroup"]
            )
        )
    return out
