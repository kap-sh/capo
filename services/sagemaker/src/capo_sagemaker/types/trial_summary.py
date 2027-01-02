"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrialSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.experiment_entity_name
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.trial_arn
    import capo_sagemaker.types.trial_source


class TrialSummary(TypedDict, closed=True):
    trial_arn: NotRequired["capo_sagemaker.types.trial_arn.TrialArn"]
    """<p>The Amazon Resource Name (ARN) of the trial.</p>"""
    trial_name: NotRequired[
        "capo_sagemaker.types.experiment_entity_name.ExperimentEntityName"
    ]
    """<p>The name of the trial.</p>"""
    display_name: NotRequired[
        "capo_sagemaker.types.experiment_entity_name.ExperimentEntityName"
    ]
    """<p>The name of the trial as displayed. If <code>DisplayName</code> isn't specified, <code>TrialName</code> is displayed.</p>"""
    trial_source: NotRequired["capo_sagemaker.types.trial_source.TrialSource"]
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the trial was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the trial was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrialSummary:
    out: TrialSummary = {}  # type: ignore[typeddict-item]
    if data.get("TrialArn") is not None:
        out["trial_arn"] = data["TrialArn"]
    if data.get("TrialName") is not None:
        out["trial_name"] = data["TrialName"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("TrialSource") is not None:
        import capo_sagemaker.types.trial_source

        out["trial_source"] = (
            capo_sagemaker.types.trial_source._deserialize_aws_json_1_1(
                data["TrialSource"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    return out
