"""Generated from Smithy shape ``com.amazonaws.kinesisvideosignaling#SendAlexaOfferToMasterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video_signaling.types.answer


class SendAlexaOfferToMasterResponse(TypedDict, closed=True):
    answer: NotRequired["capo_kinesis_video_signaling.types.answer.Answer"]
    """<p>The base64-encoded SDP answer content.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendAlexaOfferToMasterResponse:
    out: SendAlexaOfferToMasterResponse = {}  # type: ignore[typeddict-item]
    if data.get("Answer") is not None:
        out["answer"] = data["Answer"]
    return out
