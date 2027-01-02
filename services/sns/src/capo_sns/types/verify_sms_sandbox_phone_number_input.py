"""Generated from Smithy shape ``com.amazonaws.sns#VerifySMSSandboxPhoneNumberInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sns.types.otp_code
    import capo_sns.types.phone_number_string


class VerifySMSSandboxPhoneNumberInput(TypedDict, closed=True):
    phone_number: "capo_sns.types.phone_number_string.PhoneNumberString"
    """<p>The destination phone number to verify.</p>"""
    one_time_password: "capo_sns.types.otp_code.OTPCode"
    """<p>The OTP sent to the destination number from the <code>CreateSMSSandBoxPhoneNumber</code> call.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: VerifySMSSandboxPhoneNumberInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}PhoneNumber", str(value["phone_number"])))
    pairs.append((f"{key_prefix}OneTimePassword", str(value["one_time_password"])))


def _redact_sensitive(value: VerifySMSSandboxPhoneNumberInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "phone_number" in value:
        out["phone_number"] = "*** Sensitive Data Redacted ***"
    return out
