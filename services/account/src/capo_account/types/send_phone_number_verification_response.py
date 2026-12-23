"""Generated from Smithy shape ``com.amazonaws.account#SendPhoneNumberVerificationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.phone_number_verification_status


class SendPhoneNumberVerificationResponse(TypedDict, closed=True):
    status: NotRequired[
        "capo_account.types.phone_number_verification_status.PhoneNumberVerificationStatus"
    ]
    """<p>The verification status of the phone number. On a successful call, the value is <code>PENDING</code>: a verification code has been sent to the account's primary contact phone number and is awaiting entry through <a>VerifyPhoneNumber</a>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SendPhoneNumberVerificationResponse) -> dict:
    out: dict = {}
    if "status" in value:
        out["Status"] = value["status"]
    return out


def deserialize_json(data: dict) -> SendPhoneNumberVerificationResponse:
    out: SendPhoneNumberVerificationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out
