"""Generated from Smithy shape ``com.amazonaws.sagemaker#DisassociateTrialComponentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.experiment_entity_name


class DisassociateTrialComponentRequest(TypedDict, closed=True):
    trial_component_name: NotRequired[
        "capo_sagemaker.types.experiment_entity_name.ExperimentEntityName"
    ]
    """<p>The name of the component to disassociate from the trial.</p>"""
    trial_name: NotRequired[
        "capo_sagemaker.types.experiment_entity_name.ExperimentEntityName"
    ]
    """<p>The name of the trial to disassociate from.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociateTrialComponentRequest) -> dict:
    out: dict = {}
    if "trial_component_name" in value:
        out["TrialComponentName"] = value["trial_component_name"]
    if "trial_name" in value:
        out["TrialName"] = value["trial_name"]
    return out
