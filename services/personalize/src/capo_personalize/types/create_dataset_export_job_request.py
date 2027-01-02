"""Generated from Smithy shape ``com.amazonaws.personalize#CreateDatasetExportJobRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.dataset_export_job_output
    import capo_personalize.types.ingestion_mode
    import capo_personalize.types.name
    import capo_personalize.types.role_arn
    import capo_personalize.types.tags


class CreateDatasetExportJobRequest(TypedDict, closed=True):
    job_name: "capo_personalize.types.name.Name"
    """<p>The name for the dataset export job.</p>"""
    dataset_arn: "capo_personalize.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the dataset that contains the data to export.</p>"""
    ingestion_mode: NotRequired["capo_personalize.types.ingestion_mode.IngestionMode"]
    """<p>The data to export, based on how you imported the data. You can choose to export only <code>BULK</code> data that you imported using a dataset import job, only <code>PUT</code> data that you imported incrementally (using the console, PutEvents, PutUsers and PutItems operations), or <code>ALL</code> for both types. The default value is <code>PUT</code>. </p>"""
    role_arn: "capo_personalize.types.role_arn.RoleArn"
    """<p>The Amazon Resource Name (ARN) of the IAM service role that has permissions to add data to your output Amazon S3 bucket.</p>"""
    job_output: (
        "capo_personalize.types.dataset_export_job_output.DatasetExportJobOutput"
    )
    """<p>The path to the Amazon S3 bucket where the job's output is stored.</p>"""
    tags: NotRequired["capo_personalize.types.tags.Tags"]
    """<p>A list of <a href="https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html">tags</a> to apply to the dataset export job.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateDatasetExportJobRequest) -> dict:
    out: dict = {}
    out["jobName"] = value["job_name"]
    out["datasetArn"] = value["dataset_arn"]
    if "ingestion_mode" in value:
        import capo_personalize.types.ingestion_mode

        out["ingestionMode"] = (
            capo_personalize.types.ingestion_mode._serialize_aws_json_1_1(
                value["ingestion_mode"]
            )
        )
    out["roleArn"] = value["role_arn"]
    import capo_personalize.types.dataset_export_job_output

    out["jobOutput"] = (
        capo_personalize.types.dataset_export_job_output._serialize_aws_json_1_1(
            value["job_output"]
        )
    )
    if "tags" in value:
        import capo_personalize.types.tags

        out["tags"] = capo_personalize.types.tags._serialize_aws_json_1_1(value["tags"])
    return out


def _redact_sensitive(value: CreateDatasetExportJobRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        import capo_personalize.types.tags

        out["tags"] = capo_personalize.types.tags._redact_sensitive(value["tags"])
    return out
