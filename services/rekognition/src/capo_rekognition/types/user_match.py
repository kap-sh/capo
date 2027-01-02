"""Generated from Smithy shape ``com.amazonaws.rekognition#UserMatch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.matched_user
    import capo_rekognition.types.percent


class UserMatch(TypedDict, closed=True):
    similarity: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p> Describes the UserID metadata.</p>"""
    user: NotRequired["capo_rekognition.types.matched_user.MatchedUser"]
    """<p> Confidence in the match of this UserID with the input face. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UserMatch:
    out: UserMatch = {}  # type: ignore[typeddict-item]
    if data.get("Similarity") is not None:
        out["similarity"] = float(data["Similarity"])
    if data.get("User") is not None:
        import capo_rekognition.types.matched_user

        out["user"] = capo_rekognition.types.matched_user._deserialize_aws_json_1_1(
            data["User"]
        )
    return out
