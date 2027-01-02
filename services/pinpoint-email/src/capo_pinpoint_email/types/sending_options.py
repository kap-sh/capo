"""Generated from Smithy shape ``com.amazonaws.pinpointemail#SendingOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.enabled


class SendingOptions(TypedDict, closed=True):
    sending_enabled: "capo_pinpoint_email.types.enabled.Enabled"
    """<p>If <code>true</code>, email sending is enabled for the configuration set. If <code>false</code>, email sending is disabled for the configuration set.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SendingOptions) -> dict:
    out: dict = {}
    out["SendingEnabled"] = value.get("sending_enabled", False)
    return out


def _deserialize_json(data: dict) -> SendingOptions:
    out: SendingOptions = {}  # type: ignore[typeddict-item]
    if data.get("SendingEnabled") is not None:
        out["sending_enabled"] = data["SendingEnabled"]
    else:
        out["sending_enabled"] = False
    return out
