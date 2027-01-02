"""Generated from Smithy shape ``com.amazonaws.sns#DeleteSMSSandboxPhoneNumberInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sns.types.phone_number_string


class DeleteSMSSandboxPhoneNumberInput(TypedDict, closed=True):
    phone_number: "capo_sns.types.phone_number_string.PhoneNumberString"
    """<p>The destination phone number to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteSMSSandboxPhoneNumberInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}PhoneNumber", str(value["phone_number"])))


def _redact_sensitive(value: DeleteSMSSandboxPhoneNumberInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "phone_number" in value:
        out["phone_number"] = "*** Sensitive Data Redacted ***"
    return out
