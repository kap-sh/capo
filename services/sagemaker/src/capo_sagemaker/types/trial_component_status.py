"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrialComponentStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.trial_component_primary_status
    import capo_sagemaker.types.trial_component_status_message


class TrialComponentStatus(TypedDict, closed=True):
    primary_status: NotRequired[
        "capo_sagemaker.types.trial_component_primary_status.TrialComponentPrimaryStatus"
    ]
    """<p>The status of the trial component.</p>"""
    message: NotRequired[
        "capo_sagemaker.types.trial_component_status_message.TrialComponentStatusMessage"
    ]
    """<p>If the component failed, a message describing why.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TrialComponentStatus) -> dict:
    out: dict = {}
    if "primary_status" in value:
        import capo_sagemaker.types.trial_component_primary_status

        out["PrimaryStatus"] = (
            capo_sagemaker.types.trial_component_primary_status._serialize_aws_json_1_1(
                value["primary_status"]
            )
        )
    if "message" in value:
        out["Message"] = value["message"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> TrialComponentStatus:
    out: TrialComponentStatus = {}  # type: ignore[typeddict-item]
    if data.get("PrimaryStatus") is not None:
        import capo_sagemaker.types.trial_component_primary_status

        out["primary_status"] = (
            capo_sagemaker.types.trial_component_primary_status._deserialize_aws_json_1_1(
                data["PrimaryStatus"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
