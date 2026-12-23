"""Generated from Smithy shape ``com.amazonaws.account#GetContactInformationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.contact_information
    import capo_account.types.phone_number_verification_status


class GetContactInformationResponse(TypedDict, closed=True):
    contact_information: NotRequired[
        "capo_account.types.contact_information.ContactInformation"
    ]
    """<p>Contains the details of the primary contact information associated with an Amazon Web Services account.</p>"""
    verification_status: NotRequired[
        "capo_account.types.phone_number_verification_status.PhoneNumberVerificationStatus"
    ]
    """<p>The verification status of the primary contact phone number that is currently associated with the account. Valid values:</p> <ul> <li> <p> <code>VERIFIED</code>: The phone number currently on file is verified.</p> </li> <li> <p> <code>UNVERIFIED</code>: The phone number currently on file isn't verified. If you change the phone number, the status describes the new number.</p> </li> <li> <p> <code>NOT_SUPPORTED</code>: Phone number verification isn't available for this account.</p> </li> </ul> <p>This operation doesn't return <code>PENDING</code>. After you call <a>SendPhoneNumberVerification</a>, the status remains <code>UNVERIFIED</code> until <a>VerifyPhoneNumber</a> succeeds. In partitions where phone number verification isn't offered, the response doesn't include this field.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetContactInformationResponse) -> dict:
    out: dict = {}
    if "contact_information" in value:
        import capo_account.types.contact_information

        out["ContactInformation"] = (
            capo_account.types.contact_information.serialize_json(
                value["contact_information"]
            )
        )
    if "verification_status" in value:
        out["VerificationStatus"] = value["verification_status"]
    return out


def deserialize_json(data: dict) -> GetContactInformationResponse:
    out: GetContactInformationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactInformation") is not None:
        import capo_account.types.contact_information

        out["contact_information"] = (
            capo_account.types.contact_information.deserialize_json(
                data["ContactInformation"]
            )
        )
    if data.get("VerificationStatus") is not None:
        out["verification_status"] = data["VerificationStatus"]
    return out


def redact_sensitive(value: GetContactInformationResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "contact_information" in value:
        import capo_account.types.contact_information

        out["contact_information"] = (
            capo_account.types.contact_information.redact_sensitive(
                value["contact_information"]
            )
        )
    return out
