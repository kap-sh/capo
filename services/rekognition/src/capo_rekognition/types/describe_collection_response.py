"""Generated from Smithy shape ``com.amazonaws.rekognition#DescribeCollectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.date_time
    import capo_rekognition.types.string
    import capo_rekognition.types.u_long


class DescribeCollectionResponse(TypedDict, closed=True):
    face_count: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p>The number of faces that are indexed into the collection. To index faces into a collection, use <a>IndexFaces</a>.</p>"""
    face_model_version: NotRequired["capo_rekognition.types.string.String"]
    """<p>The version of the face model that's used by the collection for face detection.</p> <p>For more information, see Model versioning in the Amazon Rekognition Developer Guide.</p>"""
    collection_arn: NotRequired["capo_rekognition.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the collection.</p>"""
    creation_timestamp: NotRequired["capo_rekognition.types.date_time.DateTime"]
    """<p>The number of milliseconds since the Unix epoch time until the creation of the collection. The Unix epoch time is 00:00:00 Coordinated Universal Time (UTC), Thursday, 1 January 1970.</p>"""
    user_count: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p>The number of UserIDs assigned to the specified colleciton.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeCollectionResponse:
    out: DescribeCollectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("FaceCount") is not None:
        out["face_count"] = data["FaceCount"]
    if data.get("FaceModelVersion") is not None:
        out["face_model_version"] = data["FaceModelVersion"]
    if data.get("CollectionARN") is not None:
        out["collection_arn"] = data["CollectionARN"]
    if data.get("CreationTimestamp") is not None:
        import capo_rekognition.types.date_time

        out["creation_timestamp"] = (
            capo_rekognition.types.date_time._deserialize_aws_json_1_1(
                data["CreationTimestamp"]
            )
        )
    if data.get("UserCount") is not None:
        out["user_count"] = data["UserCount"]
    return out
