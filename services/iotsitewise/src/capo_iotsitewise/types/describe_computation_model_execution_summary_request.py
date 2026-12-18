"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DescribeComputationModelExecutionSummaryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.resolve_to_resource_type


class DescribeComputationModelExecutionSummaryRequest(TypedDict, closed=True):
    computation_model_id: "capo_iotsitewise.types.id.ID"
    """<p>The ID of the computation model.</p>"""
    resolve_to_resource_type: NotRequired[
        "capo_iotsitewise.types.resolve_to_resource_type.ResolveToResourceType"
    ]
    """<p>The type of the resolved resource.</p>"""
    resolve_to_resource_id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the resolved resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeComputationModelExecutionSummaryRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeComputationModelExecutionSummaryRequest:
    out: DescribeComputationModelExecutionSummaryRequest = {}  # type: ignore[typeddict-item]
    if data.get("computationModelId") is not None:
        out["computation_model_id"] = data["computationModelId"]
    else:
        out["computation_model_id"] = ""
    if data.get("resolveToResourceType") is not None:
        import capo_iotsitewise.types.resolve_to_resource_type

        out["resolve_to_resource_type"] = (
            capo_iotsitewise.types.resolve_to_resource_type.deserialize_json(
                data["resolveToResourceType"]
            )
        )
    if data.get("resolveToResourceId") is not None:
        out["resolve_to_resource_id"] = data["resolveToResourceId"]
    return out
