"""Generated from Smithy shape ``com.amazonaws.sagemaker#LabelingJobForWorkteamSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.account_id
    import capo_sagemaker.types.job_reference_code
    import capo_sagemaker.types.label_counters_for_workteam
    import capo_sagemaker.types.labeling_job_name
    import capo_sagemaker.types.number_of_human_workers_per_data_object
    import capo_sagemaker.types.timestamp


class LabelingJobForWorkteamSummary(TypedDict, closed=True):
    labeling_job_name: NotRequired[
        "capo_sagemaker.types.labeling_job_name.LabelingJobName"
    ]
    """<p>The name of the labeling job that the work team is assigned to.</p>"""
    job_reference_code: NotRequired[
        "capo_sagemaker.types.job_reference_code.JobReferenceCode"
    ]
    """<p>A unique identifier for a labeling job. You can use this to refer to a specific labeling job.</p>"""
    work_requester_account_id: NotRequired["capo_sagemaker.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID of the account used to start the labeling job.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the labeling job was created.</p>"""
    label_counters: NotRequired[
        "capo_sagemaker.types.label_counters_for_workteam.LabelCountersForWorkteam"
    ]
    """<p>Provides information about the progress of a labeling job.</p>"""
    number_of_human_workers_per_data_object: NotRequired[
        "capo_sagemaker.types.number_of_human_workers_per_data_object.NumberOfHumanWorkersPerDataObject"
    ]
    """<p>The configured number of workers per data object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LabelingJobForWorkteamSummary:
    out: LabelingJobForWorkteamSummary = {}  # type: ignore[typeddict-item]
    if data.get("LabelingJobName") is not None:
        out["labeling_job_name"] = data["LabelingJobName"]
    if data.get("JobReferenceCode") is not None:
        out["job_reference_code"] = data["JobReferenceCode"]
    if data.get("WorkRequesterAccountId") is not None:
        out["work_requester_account_id"] = data["WorkRequesterAccountId"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LabelCounters") is not None:
        import capo_sagemaker.types.label_counters_for_workteam

        out["label_counters"] = (
            capo_sagemaker.types.label_counters_for_workteam._deserialize_aws_json_1_1(
                data["LabelCounters"]
            )
        )
    if data.get("NumberOfHumanWorkersPerDataObject") is not None:
        out["number_of_human_workers_per_data_object"] = data[
            "NumberOfHumanWorkersPerDataObject"
        ]
    return out
