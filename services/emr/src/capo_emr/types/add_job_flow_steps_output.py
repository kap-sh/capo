"""Generated from Smithy shape ``com.amazonaws.emr#AddJobFlowStepsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.step_ids_list


class AddJobFlowStepsOutput(TypedDict, closed=True):
    step_ids: NotRequired["capo_emr.types.step_ids_list.StepIdsList"]
    """<p>The identifiers of the list of steps added to the job flow.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AddJobFlowStepsOutput:
    out: AddJobFlowStepsOutput = {}  # type: ignore[typeddict-item]
    if data.get("StepIds") is not None:
        import capo_emr.types.step_ids_list

        out["step_ids"] = capo_emr.types.step_ids_list._deserialize_aws_json_1_1(
            data["StepIds"]
        )
    return out
