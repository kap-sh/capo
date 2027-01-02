"""Generated from Smithy shape ``com.amazonaws.sagemaker#SelectedStep``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.string256


class SelectedStep(TypedDict, closed=True):
    step_name: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The name of the pipeline step.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SelectedStep) -> dict:
    out: dict = {}
    if "step_name" in value:
        out["StepName"] = value["step_name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SelectedStep:
    out: SelectedStep = {}  # type: ignore[typeddict-item]
    if data.get("StepName") is not None:
        out["step_name"] = data["StepName"]
    return out
