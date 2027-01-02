"""Generated from Smithy shape ``com.amazonaws.sns#CreateSMSSandboxPhoneNumberInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sns.types.language_code_string
    import capo_sns.types.phone_number_string


class CreateSMSSandboxPhoneNumberInput(TypedDict, closed=True):
    phone_number: "capo_sns.types.phone_number_string.PhoneNumberString"
    """<p>The destination phone number to verify. On verification, Amazon SNS adds this phone number to the list of verified phone numbers that you can send SMS messages to.</p>"""
    language_code: NotRequired["capo_sns.types.language_code_string.LanguageCodeString"]
    """<p>The language to use for sending the OTP. The default value is <code>en-US</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateSMSSandboxPhoneNumberInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}PhoneNumber", str(value["phone_number"])))
    if "language_code" in value:
        import capo_sns.types.language_code_string

        capo_sns.types.language_code_string._serialize_query(
            value["language_code"], pairs, f"{key_prefix}LanguageCode"
        )


def _redact_sensitive(value: CreateSMSSandboxPhoneNumberInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "phone_number" in value:
        out["phone_number"] = "*** Sensitive Data Redacted ***"
    return out
