"""Generated from Smithy shape ``com.amazonaws.amplifybackend#SmsSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string


class SmsSettings(TypedDict, closed=True):
    sms_message: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The contents of the SMS message.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SmsSettings) -> dict:
    out: dict = {}
    if "sms_message" in value:
        out["smsMessage"] = value["sms_message"]
    return out


def _deserialize_json(data: dict) -> SmsSettings:
    out: SmsSettings = {}  # type: ignore[typeddict-item]
    if data.get("smsMessage") is not None:
        out["sms_message"] = data["smsMessage"]
    return out
