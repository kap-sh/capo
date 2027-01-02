"""Generated from Smithy shape ``com.amazonaws.rekognition#SearchUsersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.searched_face
    import capo_rekognition.types.searched_user
    import capo_rekognition.types.string
    import capo_rekognition.types.user_match_list


class SearchUsersResponse(TypedDict, closed=True):
    user_matches: NotRequired["capo_rekognition.types.user_match_list.UserMatchList"]
    """<p>An array of UserMatch objects that matched the input face along with the confidence in the match. Array will be empty if there are no matches.</p>"""
    face_model_version: NotRequired["capo_rekognition.types.string.String"]
    """<p>Version number of the face detection model associated with the input CollectionId.</p>"""
    searched_face: NotRequired["capo_rekognition.types.searched_face.SearchedFace"]
    """<p>Contains the ID of a face that was used to search for matches in a collection.</p>"""
    searched_user: NotRequired["capo_rekognition.types.searched_user.SearchedUser"]
    """<p>Contains the ID of the UserID that was used to search for matches in a collection.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SearchUsersResponse:
    out: SearchUsersResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserMatches") is not None:
        import capo_rekognition.types.user_match_list

        out["user_matches"] = (
            capo_rekognition.types.user_match_list._deserialize_aws_json_1_1(
                data["UserMatches"]
            )
        )
    if data.get("FaceModelVersion") is not None:
        out["face_model_version"] = data["FaceModelVersion"]
    if data.get("SearchedFace") is not None:
        import capo_rekognition.types.searched_face

        out["searched_face"] = (
            capo_rekognition.types.searched_face._deserialize_aws_json_1_1(
                data["SearchedFace"]
            )
        )
    if data.get("SearchedUser") is not None:
        import capo_rekognition.types.searched_user

        out["searched_user"] = (
            capo_rekognition.types.searched_user._deserialize_aws_json_1_1(
                data["SearchedUser"]
            )
        )
    return out
