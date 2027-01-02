"""Generated from Smithy shape ``com.amazonaws.glue#IcebergRetentionMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.dpu_counts
    import capo_glue.types.dpu_duration_in_hour
    import capo_glue.types.dpu_hours
    import capo_glue.types.metric_counts


class IcebergRetentionMetrics(TypedDict, closed=True):
    number_of_data_files_deleted: "capo_glue.types.metric_counts.metricCounts"
    """<p>The number of data files deleted by the retention job run.</p>"""
    number_of_manifest_files_deleted: "capo_glue.types.metric_counts.metricCounts"
    """<p>The number of manifest files deleted by the retention job run.</p>"""
    number_of_manifest_lists_deleted: "capo_glue.types.metric_counts.metricCounts"
    """<p>The number of manifest lists deleted by the retention job run.</p>"""
    dpu_hours: "capo_glue.types.dpu_hours.dpuHours"
    """<p>The number of DPU hours consumed by the job.</p>"""
    number_of_dpus: "capo_glue.types.dpu_counts.dpuCounts"
    """<p>The number of DPUs consumed by the job, rounded up to the nearest whole number.</p>"""
    job_duration_in_hour: "capo_glue.types.dpu_duration_in_hour.dpuDurationInHour"
    """<p>The duration of the job in hours.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> IcebergRetentionMetrics:
    out: IcebergRetentionMetrics = {}  # type: ignore[typeddict-item]
    if data.get("NumberOfDataFilesDeleted") is not None:
        out["number_of_data_files_deleted"] = data["NumberOfDataFilesDeleted"]
    else:
        out["number_of_data_files_deleted"] = 0
    if data.get("NumberOfManifestFilesDeleted") is not None:
        out["number_of_manifest_files_deleted"] = data["NumberOfManifestFilesDeleted"]
    else:
        out["number_of_manifest_files_deleted"] = 0
    if data.get("NumberOfManifestListsDeleted") is not None:
        out["number_of_manifest_lists_deleted"] = data["NumberOfManifestListsDeleted"]
    else:
        out["number_of_manifest_lists_deleted"] = 0
    if data.get("DpuHours") is not None:
        out["dpu_hours"] = float(data["DpuHours"])
    else:
        out["dpu_hours"] = 0
    if data.get("NumberOfDpus") is not None:
        out["number_of_dpus"] = data["NumberOfDpus"]
    else:
        out["number_of_dpus"] = 0
    if data.get("JobDurationInHour") is not None:
        out["job_duration_in_hour"] = float(data["JobDurationInHour"])
    else:
        out["job_duration_in_hour"] = 0
    return out
