"""Generated from Smithy shape ``com.amazonaws.rekognition#ListCollectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.collection_id_list
    import capo_rekognition.types.face_model_version_list
    import capo_rekognition.types.pagination_token


class ListCollectionsResponse(TypedDict, closed=True):
    collection_ids: NotRequired[
        "capo_rekognition.types.collection_id_list.CollectionIdList"
    ]
    """<p>An array of collection IDs.</p>"""
    next_token: NotRequired["capo_rekognition.types.pagination_token.PaginationToken"]
    """<p>If the result is truncated, the response provides a <code>NextToken</code> that you can use in the subsequent request to fetch the next set of collection IDs.</p>"""
    face_model_versions: NotRequired[
        "capo_rekognition.types.face_model_version_list.FaceModelVersionList"
    ]
    """<p>Version numbers of the face detection models associated with the collections in the array <code>CollectionIds</code>. For example, the value of <code>FaceModelVersions[2]</code> is the version number for the face detection model used by the collection in <code>CollectionId[2]</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCollectionsResponse:
    out: ListCollectionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CollectionIds") is not None:
        import capo_rekognition.types.collection_id_list

        out["collection_ids"] = (
            capo_rekognition.types.collection_id_list._deserialize_aws_json_1_1(
                data["CollectionIds"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("FaceModelVersions") is not None:
        import capo_rekognition.types.face_model_version_list

        out["face_model_versions"] = (
            capo_rekognition.types.face_model_version_list._deserialize_aws_json_1_1(
                data["FaceModelVersions"]
            )
        )
    return out
