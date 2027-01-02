"""Generated from Smithy shape ``com.amazonaws.codecatalyst#VerifySessionResponse``."""

from typing_extensions import NotRequired, TypedDict


class VerifySessionResponse(TypedDict, closed=True):
    identity: NotRequired["str"]
    """<p>The system-generated unique ID of the user in Amazon CodeCatalyst.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VerifySessionResponse:
    out: VerifySessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("identity") is not None:
        out["identity"] = data["identity"]
    return out
