"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DescribeComputationModelExecutionSummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.computation_model_execution_summary
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.resolve_to


class DescribeComputationModelExecutionSummaryResponse(TypedDict, closed=True):
    computation_model_id: "capo_iotsitewise.types.id.ID"
    """<p>The ID of the computation model.</p>"""
    resolve_to: NotRequired["capo_iotsitewise.types.resolve_to.ResolveTo"]
    """<p>The detailed resource this execution summary resolves to.</p>"""
    computation_model_execution_summary: "capo_iotsitewise.types.computation_model_execution_summary.ComputationModelExecutionSummary"
    """<p>Contains the execution summary of the computation model.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeComputationModelExecutionSummaryResponse:
    out: DescribeComputationModelExecutionSummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("computationModelId") is not None:
        out["computation_model_id"] = data["computationModelId"]
    else:
        out["computation_model_id"] = ""
    if data.get("resolveTo") is not None:
        import capo_iotsitewise.types.resolve_to

        out["resolve_to"] = capo_iotsitewise.types.resolve_to._deserialize_json(
            data["resolveTo"]
        )
    if data.get("computationModelExecutionSummary") is not None:
        import capo_iotsitewise.types.computation_model_execution_summary

        out["computation_model_execution_summary"] = (
            capo_iotsitewise.types.computation_model_execution_summary._deserialize_json(
                data["computationModelExecutionSummary"]
            )
        )
    else:
        out["computation_model_execution_summary"] = {}
    return out
