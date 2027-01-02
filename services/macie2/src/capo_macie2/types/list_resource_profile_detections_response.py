"""Generated from Smithy shape ``com.amazonaws.macie2#ListResourceProfileDetectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_detection
    import capo_macie2.types.__string


class ListResourceProfileDetectionsResponse(TypedDict, closed=True):
    detections: NotRequired["capo_macie2.types.__list_of_detection.__listOfDetection"]
    """<p>An array of objects, one for each type of sensitive data that Amazon Macie found in the bucket. Each object reports the number of occurrences of the specified type and provides information about the custom data identifier or managed data identifier that detected the data.</p>"""
    next_token: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListResourceProfileDetectionsResponse:
    out: ListResourceProfileDetectionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("detections") is not None:
        import capo_macie2.types.__list_of_detection

        out["detections"] = capo_macie2.types.__list_of_detection._deserialize_json(
            data["detections"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
