"""Generated from Smithy shape ``com.amazonaws.rekognition#GetCelebrityInfoResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.known_gender
    import capo_rekognition.types.string
    import capo_rekognition.types.urls


class GetCelebrityInfoResponse(TypedDict, closed=True):
    urls: NotRequired["capo_rekognition.types.urls.Urls"]
    """<p>An array of URLs pointing to additional celebrity information. </p>"""
    name: NotRequired["capo_rekognition.types.string.String"]
    """<p>The name of the celebrity.</p>"""
    known_gender: NotRequired["capo_rekognition.types.known_gender.KnownGender"]
    """<p>Retrieves the known gender for the celebrity.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCelebrityInfoResponse:
    out: GetCelebrityInfoResponse = {}  # type: ignore[typeddict-item]
    if data.get("Urls") is not None:
        import capo_rekognition.types.urls

        out["urls"] = capo_rekognition.types.urls._deserialize_aws_json_1_1(
            data["Urls"]
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("KnownGender") is not None:
        import capo_rekognition.types.known_gender

        out["known_gender"] = (
            capo_rekognition.types.known_gender._deserialize_aws_json_1_1(
                data["KnownGender"]
            )
        )
    return out
