"""Generated from Smithy shape ``com.amazonaws.machinelearning#GetBatchPredictionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.aws_user_arn
    import capo_machine_learning.types.entity_id
    import capo_machine_learning.types.entity_name
    import capo_machine_learning.types.entity_status
    import capo_machine_learning.types.epoch_time
    import capo_machine_learning.types.long_type
    import capo_machine_learning.types.message
    import capo_machine_learning.types.presigned_s3_url
    import capo_machine_learning.types.s3_url


class GetBatchPredictionOutput(TypedDict, closed=True):
    batch_prediction_id: NotRequired["capo_machine_learning.types.entity_id.EntityId"]
    """<p>An ID assigned to the <code>BatchPrediction</code> at creation. This value should be identical to the value of the <code>BatchPredictionID</code> in the request.</p>"""
    ml_model_id: NotRequired["capo_machine_learning.types.entity_id.EntityId"]
    """<p>The ID of the <code>MLModel</code> that generated predictions for the <code>BatchPrediction</code> request.</p>"""
    batch_prediction_data_source_id: NotRequired[
        "capo_machine_learning.types.entity_id.EntityId"
    ]
    """<p>The ID of the <code>DataSource</code> that was used to create the <code>BatchPrediction</code>. </p>"""
    input_data_location_s3: NotRequired["capo_machine_learning.types.s3_url.S3Url"]
    """<p>The location of the data file or directory in Amazon Simple Storage Service (Amazon S3).</p>"""
    created_by_iam_user: NotRequired[
        "capo_machine_learning.types.aws_user_arn.AwsUserArn"
    ]
    """<p>The AWS user account that invoked the <code>BatchPrediction</code>. The account type can be either an AWS root account or an AWS Identity and Access Management (IAM) user account.</p>"""
    created_at: NotRequired["capo_machine_learning.types.epoch_time.EpochTime"]
    """<p>The time when the <code>BatchPrediction</code> was created. The time is expressed in epoch time.</p>"""
    last_updated_at: NotRequired["capo_machine_learning.types.epoch_time.EpochTime"]
    """<p>The time of the most recent edit to <code>BatchPrediction</code>. The time is expressed in epoch time.</p>"""
    name: NotRequired["capo_machine_learning.types.entity_name.EntityName"]
    """<p>A user-supplied name or description of the <code>BatchPrediction</code>.</p>"""
    status: NotRequired["capo_machine_learning.types.entity_status.EntityStatus"]
    """<p>The status of the <code>BatchPrediction</code>, which can be one of the following values:</p> <ul> <li> <p> <code>PENDING</code> - Amazon Machine Learning (Amazon ML) submitted a request to generate batch predictions.</p> </li> <li> <p> <code>INPROGRESS</code> - The batch predictions are in progress.</p> </li> <li> <p> <code>FAILED</code> - The request to perform a batch prediction did not run to completion. It is not usable.</p> </li> <li> <p> <code>COMPLETED</code> - The batch prediction process completed successfully.</p> </li> <li> <p> <code>DELETED</code> - The <code>BatchPrediction</code> is marked as deleted. It is not usable.</p> </li> </ul>"""
    output_uri: NotRequired["capo_machine_learning.types.s3_url.S3Url"]
    """<p>The location of an Amazon S3 bucket or directory to receive the operation results.</p>"""
    log_uri: NotRequired["capo_machine_learning.types.presigned_s3_url.PresignedS3Url"]
    """<p>A link to the file that contains logs of the <code>CreateBatchPrediction</code> operation.</p>"""
    message: NotRequired["capo_machine_learning.types.message.Message"]
    """<p>A description of the most recent details about processing the batch prediction request.</p>"""
    compute_time: NotRequired["capo_machine_learning.types.long_type.LongType"]
    """<p>The approximate CPU time in milliseconds that Amazon Machine Learning spent processing the <code>BatchPrediction</code>, normalized and scaled on computation resources. <code>ComputeTime</code> is only available if the <code>BatchPrediction</code> is in the <code>COMPLETED</code> state.</p>"""
    finished_at: NotRequired["capo_machine_learning.types.epoch_time.EpochTime"]
    """<p>The epoch time when Amazon Machine Learning marked the <code>BatchPrediction</code> as <code>COMPLETED</code> or <code>FAILED</code>. <code>FinishedAt</code> is only available when the <code>BatchPrediction</code> is in the <code>COMPLETED</code> or <code>FAILED</code> state.</p>"""
    started_at: NotRequired["capo_machine_learning.types.epoch_time.EpochTime"]
    """<p>The epoch time when Amazon Machine Learning marked the <code>BatchPrediction</code> as <code>INPROGRESS</code>. <code>StartedAt</code> isn't available if the <code>BatchPrediction</code> is in the <code>PENDING</code> state.</p>"""
    total_record_count: NotRequired["capo_machine_learning.types.long_type.LongType"]
    """<p>The number of total records that Amazon Machine Learning saw while processing the <code>BatchPrediction</code>.</p>"""
    invalid_record_count: NotRequired["capo_machine_learning.types.long_type.LongType"]
    """<p>The number of invalid records that Amazon Machine Learning saw while processing the <code>BatchPrediction</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetBatchPredictionOutput:
    out: GetBatchPredictionOutput = {}  # type: ignore[typeddict-item]
    if data.get("BatchPredictionId") is not None:
        out["batch_prediction_id"] = data["BatchPredictionId"]
    if data.get("MLModelId") is not None:
        out["ml_model_id"] = data["MLModelId"]
    if data.get("BatchPredictionDataSourceId") is not None:
        out["batch_prediction_data_source_id"] = data["BatchPredictionDataSourceId"]
    if data.get("InputDataLocationS3") is not None:
        out["input_data_location_s3"] = data["InputDataLocationS3"]
    if data.get("CreatedByIamUser") is not None:
        out["created_by_iam_user"] = data["CreatedByIamUser"]
    if data.get("CreatedAt") is not None:
        import capo_machine_learning.types.epoch_time

        out["created_at"] = (
            capo_machine_learning.types.epoch_time._deserialize_aws_json_1_1(
                data["CreatedAt"]
            )
        )
    if data.get("LastUpdatedAt") is not None:
        import capo_machine_learning.types.epoch_time

        out["last_updated_at"] = (
            capo_machine_learning.types.epoch_time._deserialize_aws_json_1_1(
                data["LastUpdatedAt"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_machine_learning.types.entity_status

        out["status"] = (
            capo_machine_learning.types.entity_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("OutputUri") is not None:
        out["output_uri"] = data["OutputUri"]
    if data.get("LogUri") is not None:
        out["log_uri"] = data["LogUri"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("ComputeTime") is not None:
        out["compute_time"] = data["ComputeTime"]
    if data.get("FinishedAt") is not None:
        import capo_machine_learning.types.epoch_time

        out["finished_at"] = (
            capo_machine_learning.types.epoch_time._deserialize_aws_json_1_1(
                data["FinishedAt"]
            )
        )
    if data.get("StartedAt") is not None:
        import capo_machine_learning.types.epoch_time

        out["started_at"] = (
            capo_machine_learning.types.epoch_time._deserialize_aws_json_1_1(
                data["StartedAt"]
            )
        )
    if data.get("TotalRecordCount") is not None:
        out["total_record_count"] = data["TotalRecordCount"]
    if data.get("InvalidRecordCount") is not None:
        out["invalid_record_count"] = data["InvalidRecordCount"]
    return out
