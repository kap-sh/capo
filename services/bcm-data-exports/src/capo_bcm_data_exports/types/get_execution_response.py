"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#GetExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.execution_status
    import capo_bcm_data_exports.types.export
    import capo_bcm_data_exports.types.generic_string


class GetExecutionResponse(TypedDict, closed=True):
    execution_id: NotRequired[
        "capo_bcm_data_exports.types.generic_string.GenericString"
    ]
    """<p>The ID for this specific execution.</p>"""
    export: NotRequired["capo_bcm_data_exports.types.export.Export"]
    """<p>The export data for this specific execution. This export data is a snapshot from when the execution was generated. The data could be different from the current export data if the export was updated since the execution was generated.</p>"""
    execution_status: NotRequired[
        "capo_bcm_data_exports.types.execution_status.ExecutionStatus"
    ]
    """<p>The status of this specific execution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetExecutionResponse:
    out: GetExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ExecutionId") is not None:
        out["execution_id"] = data["ExecutionId"]
    if data.get("Export") is not None:
        import capo_bcm_data_exports.types.export

        out["export"] = capo_bcm_data_exports.types.export._deserialize_aws_json_1_1(
            data["Export"]
        )
    if data.get("ExecutionStatus") is not None:
        import capo_bcm_data_exports.types.execution_status

        out["execution_status"] = (
            capo_bcm_data_exports.types.execution_status._deserialize_aws_json_1_1(
                data["ExecutionStatus"]
            )
        )
    return out
