"""Generated from Smithy shape ``com.amazonaws.rekognition#GetFaceLivenessSessionResultsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.audit_image
    import capo_rekognition.types.audit_images
    import capo_rekognition.types.challenge
    import capo_rekognition.types.feedback_list
    import capo_rekognition.types.liveness_session_id
    import capo_rekognition.types.liveness_session_status
    import capo_rekognition.types.percent
    import capo_rekognition.types.session_metadata


class GetFaceLivenessSessionResultsResponse(TypedDict, closed=True):
    session_id: "capo_rekognition.types.liveness_session_id.LivenessSessionId"
    """<p>The sessionId for which this request was called.</p>"""
    status: "capo_rekognition.types.liveness_session_status.LivenessSessionStatus"
    """<p>Represents a status corresponding to the state of the session. Possible statuses are: CREATED, IN_PROGRESS, SUCCEEDED, FAILED, EXPIRED.</p>"""
    confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>Probabalistic confidence score for if the person in the given video was live, represented as a float value between 0 to 100.</p>"""
    reference_image: NotRequired["capo_rekognition.types.audit_image.AuditImage"]
    """<p>A high-quality image from the Face Liveness video that can be used for face comparison or search. It includes a bounding box of the face and the Base64-encoded bytes that return an image. If the CreateFaceLivenessSession request included an OutputConfig argument, the image will be uploaded to an S3Object specified in the output configuration. In case the reference image is not returned, it's recommended to retry the Liveness check.</p>"""
    audit_images: NotRequired["capo_rekognition.types.audit_images.AuditImages"]
    """<p>A set of images from the Face Liveness video that can be used for audit purposes. It includes a bounding box of the face and the Base64-encoded bytes that return an image. If the CreateFaceLivenessSession request included an OutputConfig argument, the image will be uploaded to an S3Object specified in the output configuration. If no Amazon S3 bucket is defined, raw bytes are sent instead.</p>"""
    challenge: NotRequired["capo_rekognition.types.challenge.Challenge"]
    """<p>Contains information regarding the challenge type used for the Face Liveness check.</p>"""
    feedback: NotRequired["capo_rekognition.types.feedback_list.FeedbackList"]
    """<p>A list of conditions that were detected in the Face Liveness video and that contributed to the returned <code>Confidence</code> score. Each item contains a code and a human-readable message. Feedback is returned only for sessions with a <code>Status</code> of <code>SUCCEEDED</code>, and the list is empty when no such conditions were detected.</p>"""
    metadata: NotRequired["capo_rekognition.types.session_metadata.SessionMetadata"]
    """<p>Metadata about the client that streamed the video for the Face Liveness session.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetFaceLivenessSessionResultsResponse:
    out: GetFaceLivenessSessionResultsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SessionId") is not None:
        out["session_id"] = data["SessionId"]
    else:
        out["session_id"] = ""
    if data.get("Status") is not None:
        import capo_rekognition.types.liveness_session_status

        out["status"] = (
            capo_rekognition.types.liveness_session_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_rekognition.types.liveness_session_status.LivenessSessionStatus", ""
        )
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    if data.get("ReferenceImage") is not None:
        import capo_rekognition.types.audit_image

        out["reference_image"] = (
            capo_rekognition.types.audit_image._deserialize_aws_json_1_1(
                data["ReferenceImage"]
            )
        )
    if data.get("AuditImages") is not None:
        import capo_rekognition.types.audit_images

        out["audit_images"] = (
            capo_rekognition.types.audit_images._deserialize_aws_json_1_1(
                data["AuditImages"]
            )
        )
    if data.get("Challenge") is not None:
        import capo_rekognition.types.challenge

        out["challenge"] = capo_rekognition.types.challenge._deserialize_aws_json_1_1(
            data["Challenge"]
        )
    if data.get("Feedback") is not None:
        import capo_rekognition.types.feedback_list

        out["feedback"] = (
            capo_rekognition.types.feedback_list._deserialize_aws_json_1_1(
                data["Feedback"]
            )
        )
    if data.get("Metadata") is not None:
        import capo_rekognition.types.session_metadata

        out["metadata"] = (
            capo_rekognition.types.session_metadata._deserialize_aws_json_1_1(
                data["Metadata"]
            )
        )
    return out


def _redact_sensitive(value: GetFaceLivenessSessionResultsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "reference_image" in value:
        import capo_rekognition.types.audit_image

        out["reference_image"] = capo_rekognition.types.audit_image._redact_sensitive(
            value["reference_image"]
        )
    if "audit_images" in value:
        import capo_rekognition.types.audit_images

        out["audit_images"] = capo_rekognition.types.audit_images._redact_sensitive(
            value["audit_images"]
        )
    return out
