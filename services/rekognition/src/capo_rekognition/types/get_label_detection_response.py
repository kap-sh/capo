"""Generated from Smithy shape ``com.amazonaws.rekognition#GetLabelDetectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.get_label_detection_request_metadata
    import capo_rekognition.types.job_id
    import capo_rekognition.types.job_tag
    import capo_rekognition.types.label_detections
    import capo_rekognition.types.pagination_token
    import capo_rekognition.types.status_message
    import capo_rekognition.types.string
    import capo_rekognition.types.video
    import capo_rekognition.types.video_job_status
    import capo_rekognition.types.video_metadata


class GetLabelDetectionResponse(TypedDict, closed=True):
    job_status: NotRequired["capo_rekognition.types.video_job_status.VideoJobStatus"]
    """<p>The current status of the label detection job.</p>"""
    status_message: NotRequired["capo_rekognition.types.status_message.StatusMessage"]
    """<p>If the job fails, <code>StatusMessage</code> provides a descriptive error message.</p>"""
    video_metadata: NotRequired["capo_rekognition.types.video_metadata.VideoMetadata"]
    """<p>Information about a video that Amazon Rekognition Video analyzed. <code>Videometadata</code> is returned in every page of paginated responses from a Amazon Rekognition video operation.</p>"""
    next_token: NotRequired["capo_rekognition.types.pagination_token.PaginationToken"]
    """<p>If the response is truncated, Amazon Rekognition Video returns this token that you can use in the subsequent request to retrieve the next set of labels.</p>"""
    labels: NotRequired["capo_rekognition.types.label_detections.LabelDetections"]
    """<p>An array of labels detected in the video. Each element contains the detected label and the time, in milliseconds from the start of the video, that the label was detected. </p>"""
    label_model_version: NotRequired["capo_rekognition.types.string.String"]
    """<p>Version number of the label detection model that was used to detect labels.</p>"""
    job_id: NotRequired["capo_rekognition.types.job_id.JobId"]
    """<p>Job identifier for the label detection operation for which you want to obtain results. The job identifer is returned by an initial call to StartLabelDetection.</p>"""
    video: NotRequired["capo_rekognition.types.video.Video"]
    job_tag: NotRequired["capo_rekognition.types.job_tag.JobTag"]
    """<p>A job identifier specified in the call to StartLabelDetection and returned in the job completion notification sent to your Amazon Simple Notification Service topic.</p>"""
    get_request_metadata: NotRequired[
        "capo_rekognition.types.get_label_detection_request_metadata.GetLabelDetectionRequestMetadata"
    ]
    """<p>Information about the paramters used when getting a response. Includes information on aggregation and sorting methods.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLabelDetectionResponse:
    out: GetLabelDetectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobStatus") is not None:
        import capo_rekognition.types.video_job_status

        out["job_status"] = (
            capo_rekognition.types.video_job_status._deserialize_aws_json_1_1(
                data["JobStatus"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("VideoMetadata") is not None:
        import capo_rekognition.types.video_metadata

        out["video_metadata"] = (
            capo_rekognition.types.video_metadata._deserialize_aws_json_1_1(
                data["VideoMetadata"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Labels") is not None:
        import capo_rekognition.types.label_detections

        out["labels"] = (
            capo_rekognition.types.label_detections._deserialize_aws_json_1_1(
                data["Labels"]
            )
        )
    if data.get("LabelModelVersion") is not None:
        out["label_model_version"] = data["LabelModelVersion"]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    if data.get("Video") is not None:
        import capo_rekognition.types.video

        out["video"] = capo_rekognition.types.video._deserialize_aws_json_1_1(
            data["Video"]
        )
    if data.get("JobTag") is not None:
        out["job_tag"] = data["JobTag"]
    if data.get("GetRequestMetadata") is not None:
        import capo_rekognition.types.get_label_detection_request_metadata

        out["get_request_metadata"] = (
            capo_rekognition.types.get_label_detection_request_metadata._deserialize_aws_json_1_1(
                data["GetRequestMetadata"]
            )
        )
    return out
