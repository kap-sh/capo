"""Generated from Smithy shape ``com.amazonaws.rekognition#DeleteCollectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.u_integer


class DeleteCollectionResponse(TypedDict, closed=True):
    status_code: NotRequired["capo_rekognition.types.u_integer.UInteger"]
    """<p>HTTP status code that indicates the result of the operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteCollectionResponse:
    out: DeleteCollectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("StatusCode") is not None:
        out["status_code"] = data["StatusCode"]
    return out
