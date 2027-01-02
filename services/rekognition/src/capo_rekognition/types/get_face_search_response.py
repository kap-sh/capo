"""Generated from Smithy shape ``com.amazonaws.rekognition#GetFaceSearchResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.job_id
    import capo_rekognition.types.job_tag
    import capo_rekognition.types.pagination_token
    import capo_rekognition.types.person_matches
    import capo_rekognition.types.status_message
    import capo_rekognition.types.video
    import capo_rekognition.types.video_job_status
    import capo_rekognition.types.video_metadata


class GetFaceSearchResponse(TypedDict, closed=True):
    job_status: NotRequired["capo_rekognition.types.video_job_status.VideoJobStatus"]
    """<p>The current status of the face search job.</p>"""
    status_message: NotRequired["capo_rekognition.types.status_message.StatusMessage"]
    """<p>If the job fails, <code>StatusMessage</code> provides a descriptive error message.</p>"""
    next_token: NotRequired["capo_rekognition.types.pagination_token.PaginationToken"]
    """<p>If the response is truncated, Amazon Rekognition Video returns this token that you can use in the subsequent request to retrieve the next set of search results. </p>"""
    video_metadata: NotRequired["capo_rekognition.types.video_metadata.VideoMetadata"]
    """<p>Information about a video that Amazon Rekognition analyzed. <code>Videometadata</code> is returned in every page of paginated responses from a Amazon Rekognition Video operation. </p>"""
    persons: NotRequired["capo_rekognition.types.person_matches.PersonMatches"]
    """<p>An array of persons, <a>PersonMatch</a>, in the video whose face(s) match the face(s) in an Amazon Rekognition collection. It also includes time information for when persons are matched in the video. You specify the input collection in an initial call to <code>StartFaceSearch</code>. Each <code>Persons</code> element includes a time the person was matched, face match details (<code>FaceMatches</code>) for matching faces in the collection, and person information (<code>Person</code>) for the matched person. </p>"""
    job_id: NotRequired["capo_rekognition.types.job_id.JobId"]
    """<p>Job identifier for the face search operation for which you want to obtain results. The job identifer is returned by an initial call to StartFaceSearch.</p>"""
    video: NotRequired["capo_rekognition.types.video.Video"]
    job_tag: NotRequired["capo_rekognition.types.job_tag.JobTag"]
    """<p>A job identifier specified in the call to StartFaceSearch and returned in the job completion notification sent to your Amazon Simple Notification Service topic.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetFaceSearchResponse:
    out: GetFaceSearchResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobStatus") is not None:
        import capo_rekognition.types.video_job_status

        out["job_status"] = (
            capo_rekognition.types.video_job_status._deserialize_aws_json_1_1(
                data["JobStatus"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("VideoMetadata") is not None:
        import capo_rekognition.types.video_metadata

        out["video_metadata"] = (
            capo_rekognition.types.video_metadata._deserialize_aws_json_1_1(
                data["VideoMetadata"]
            )
        )
    if data.get("Persons") is not None:
        import capo_rekognition.types.person_matches

        out["persons"] = (
            capo_rekognition.types.person_matches._deserialize_aws_json_1_1(
                data["Persons"]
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
