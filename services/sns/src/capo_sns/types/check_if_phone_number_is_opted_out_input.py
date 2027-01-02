"""Generated from Smithy shape ``com.amazonaws.sns#CheckIfPhoneNumberIsOptedOutInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sns.types.phone_number


class CheckIfPhoneNumberIsOptedOutInput(TypedDict, closed=True):
    phone_number: "capo_sns.types.phone_number.PhoneNumber"
    """<p>The phone number for which you want to check the opt out status.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CheckIfPhoneNumberIsOptedOutInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}phoneNumber", str(value["phone_number"])))


def _redact_sensitive(value: CheckIfPhoneNumberIsOptedOutInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "phone_number" in value:
        out["phone_number"] = "*** Sensitive Data Redacted ***"
    return out
