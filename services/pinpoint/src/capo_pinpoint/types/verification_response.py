"""Generated from Smithy shape ``com.amazonaws.pinpoint#VerificationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__boolean


class VerificationResponse(TypedDict, closed=True):
    valid: NotRequired["capo_pinpoint.types.__boolean.__boolean"]
    """<p>Specifies whether the OTP is valid or not.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VerificationResponse:
    out: VerificationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Valid") is not None:
        out["valid"] = data["Valid"]
    return out
