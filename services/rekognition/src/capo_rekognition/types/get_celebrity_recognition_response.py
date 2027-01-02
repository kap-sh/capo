"""Generated from Smithy shape ``com.amazonaws.rekognition#GetCelebrityRecognitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.celebrity_recognitions
    import capo_rekognition.types.job_id
    import capo_rekognition.types.job_tag
    import capo_rekognition.types.pagination_token
    import capo_rekognition.types.status_message
    import capo_rekognition.types.video
    import capo_rekognition.types.video_job_status
    import capo_rekognition.types.video_metadata


class GetCelebrityRecognitionResponse(TypedDict, closed=True):
    job_status: NotRequired["capo_rekognition.types.video_job_status.VideoJobStatus"]
    """<p>The current status of the celebrity recognition job.</p>"""
    status_message: NotRequired["capo_rekognition.types.status_message.StatusMessage"]
    """<p>If the job fails, <code>StatusMessage</code> provides a descriptive error message.</p>"""
    video_metadata: NotRequired["capo_rekognition.types.video_metadata.VideoMetadata"]
    """<p>Information about a video that Amazon Rekognition Video analyzed. <code>Videometadata</code> is returned in every page of paginated responses from a Amazon Rekognition Video operation.</p>"""
    next_token: NotRequired["capo_rekognition.types.pagination_token.PaginationToken"]
    """<p>If the response is truncated, Amazon Rekognition Video returns this token that you can use in the subsequent request to retrieve the next set of celebrities.</p>"""
    celebrities: NotRequired[
        "capo_rekognition.types.celebrity_recognitions.CelebrityRecognitions"
    ]
    """<p>Array of celebrities recognized in the video.</p>"""
    job_id: NotRequired["capo_rekognition.types.job_id.JobId"]
    """<p>Job identifier for the celebrity recognition operation for which you want to obtain results. The job identifer is returned by an initial call to StartCelebrityRecognition.</p>"""
    video: NotRequired["capo_rekognition.types.video.Video"]
    job_tag: NotRequired["capo_rekognition.types.job_tag.JobTag"]
    """<p>A job identifier specified in the call to StartCelebrityRecognition and returned in the job completion notification sent to your Amazon Simple Notification Service topic.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCelebrityRecognitionResponse:
    out: GetCelebrityRecognitionResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("Celebrities") is not None:
        import capo_rekognition.types.celebrity_recognitions

        out["celebrities"] = (
            capo_rekognition.types.celebrity_recognitions._deserialize_aws_json_1_1(
                data["Celebrities"]
            )
        )
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    if data.get("Video") is not None:
        import capo_rekognition.types.video

        out["video"] = capo_rekognition.types.video._deserialize_aws_json_1_1(
            data["Video"]
        )
    if data.get("JobTag") is not None:
        out["job_tag"] = data["JobTag"]
    return out
