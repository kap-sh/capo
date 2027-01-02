"""Generated from Smithy shape ``com.amazonaws.xray#StartTraceRetrievalResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.retrieval_token


class StartTraceRetrievalResult(TypedDict, closed=True):
    retrieval_token: NotRequired["capo_xray.types.retrieval_token.RetrievalToken"]
    """<p> Retrieval token. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartTraceRetrievalResult:
    out: StartTraceRetrievalResult = {}  # type: ignore[typeddict-item]
    if data.get("RetrievalToken") is not None:
        out["retrieval_token"] = data["RetrievalToken"]
    return out
