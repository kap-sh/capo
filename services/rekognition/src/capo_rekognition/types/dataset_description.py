"""Generated from Smithy shape ``com.amazonaws.rekognition#DatasetDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.dataset_stats
    import capo_rekognition.types.dataset_status
    import capo_rekognition.types.dataset_status_message_code
    import capo_rekognition.types.date_time
    import capo_rekognition.types.status_message


class DatasetDescription(TypedDict, closed=True):
    creation_timestamp: NotRequired["capo_rekognition.types.date_time.DateTime"]
    """<p> The Unix timestamp for the time and date that the dataset was created. </p>"""
    last_updated_timestamp: NotRequired["capo_rekognition.types.date_time.DateTime"]
    """<p> The Unix timestamp for the date and time that the dataset was last updated. </p>"""
    status: NotRequired["capo_rekognition.types.dataset_status.DatasetStatus"]
    """<p> The status of the dataset. </p>"""
    status_message: NotRequired["capo_rekognition.types.status_message.StatusMessage"]
    """<p> The status message for the dataset. </p>"""
    status_message_code: NotRequired[
        "capo_rekognition.types.dataset_status_message_code.DatasetStatusMessageCode"
    ]
    """<p> The status message code for the dataset operation. If a service error occurs, try the API call again later. If a client error occurs, check the input parameters to the dataset API call that failed. </p>"""
    dataset_stats: NotRequired["capo_rekognition.types.dataset_stats.DatasetStats"]
    """<p> The status message code for the dataset. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DatasetDescription:
    out: DatasetDescription = {}  # type: ignore[typeddict-item]
    if data.get("CreationTimestamp") is not None:
        import capo_rekognition.types.date_time

        out["creation_timestamp"] = (
            capo_rekognition.types.date_time._deserialize_aws_json_1_1(
                data["CreationTimestamp"]
            )
        )
    if data.get("LastUpdatedTimestamp") is not None:
        import capo_rekognition.types.date_time

        out["last_updated_timestamp"] = (
            capo_rekognition.types.date_time._deserialize_aws_json_1_1(
                data["LastUpdatedTimestamp"]
            )
        )
    if data.get("Status") is not None:
        import capo_rekognition.types.dataset_status

        out["status"] = capo_rekognition.types.dataset_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("StatusMessageCode") is not None:
        import capo_rekognition.types.dataset_status_message_code

        out["status_message_code"] = (
            capo_rekognition.types.dataset_status_message_code._deserialize_aws_json_1_1(
                data["StatusMessageCode"]
            )
        )
    if data.get("DatasetStats") is not None:
        import capo_rekognition.types.dataset_stats

        out["dataset_stats"] = (
            capo_rekognition.types.dataset_stats._deserialize_aws_json_1_1(
                data["DatasetStats"]
            )
        )
    return out
