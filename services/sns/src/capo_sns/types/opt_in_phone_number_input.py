"""Generated from Smithy shape ``com.amazonaws.sns#OptInPhoneNumberInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sns.types.phone_number


class OptInPhoneNumberInput(TypedDict, closed=True):
    phone_number: "capo_sns.types.phone_number.PhoneNumber"
    """<p>The phone number to opt in. Use E.164 format.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: OptInPhoneNumberInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}phoneNumber", str(value["phone_number"])))


def _redact_sensitive(value: OptInPhoneNumberInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "phone_number" in value:
        out["phone_number"] = "*** Sensitive Data Redacted ***"
    return out
