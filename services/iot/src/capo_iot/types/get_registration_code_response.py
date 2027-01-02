"""Generated from Smithy shape ``com.amazonaws.iot#GetRegistrationCodeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.registration_code


class GetRegistrationCodeResponse(TypedDict, closed=True):
    registration_code: NotRequired["capo_iot.types.registration_code.RegistrationCode"]
    """<p>The CA certificate registration code.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRegistrationCodeResponse:
    out: GetRegistrationCodeResponse = {}  # type: ignore[typeddict-item]
    if data.get("registrationCode") is not None:
        out["registration_code"] = data["registrationCode"]
    return out
