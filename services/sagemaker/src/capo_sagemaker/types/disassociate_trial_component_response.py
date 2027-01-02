"""Generated from Smithy shape ``com.amazonaws.sagemaker#DisassociateTrialComponentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.trial_arn
    import capo_sagemaker.types.trial_component_arn


class DisassociateTrialComponentResponse(TypedDict, closed=True):
    trial_component_arn: NotRequired[
        "capo_sagemaker.types.trial_component_arn.TrialComponentArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the trial component.</p>"""
    trial_arn: NotRequired["capo_sagemaker.types.trial_arn.TrialArn"]
    """<p>The Amazon Resource Name (ARN) of the trial.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DisassociateTrialComponentResponse:
    out: DisassociateTrialComponentResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrialComponentArn") is not None:
        out["trial_component_arn"] = data["TrialComponentArn"]
    if data.get("TrialArn") is not None:
        out["trial_arn"] = data["TrialArn"]
    return out
