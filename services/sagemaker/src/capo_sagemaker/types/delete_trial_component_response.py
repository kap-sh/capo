"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeleteTrialComponentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.trial_component_arn


class DeleteTrialComponentResponse(TypedDict, closed=True):
    trial_component_arn: NotRequired[
        "capo_sagemaker.types.trial_component_arn.TrialComponentArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the component is being deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteTrialComponentResponse:
    out: DeleteTrialComponentResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrialComponentArn") is not None:
        out["trial_component_arn"] = data["TrialComponentArn"]
    return out
