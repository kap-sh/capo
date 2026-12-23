"""Generated from Smithy shape ``com.amazonaws.account#VerifyPhoneNumberResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.phone_number_verification_status


class VerifyPhoneNumberResponse(TypedDict, closed=True):
    status: NotRequired[
        "capo_account.types.phone_number_verification_status.PhoneNumberVerificationStatus"
    ]
    """<p>The verification status of the phone number. On a successful call, the value is <code>VERIFIED</code>: the passcode matched and the account's primary contact phone number is now verified.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: VerifyPhoneNumberResponse) -> dict:
    out: dict = {}
    if "status" in value:
        out["Status"] = value["status"]
    return out


def deserialize_json(data: dict) -> VerifyPhoneNumberResponse:
    out: VerifyPhoneNumberResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out
