"""Generated from Smithy shape ``com.amazonaws.pinpoint#UpdateApnsVoipSandboxChannelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.apns_voip_sandbox_channel_request


class UpdateApnsVoipSandboxChannelRequest(TypedDict, closed=True):
    apns_voip_sandbox_channel_request: NotRequired[
        "capo_pinpoint.types.apns_voip_sandbox_channel_request.APNSVoipSandboxChannelRequest"
    ]
    application_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the application. This identifier is displayed as the <b>Project ID</b> on the Amazon Pinpoint console.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateApnsVoipSandboxChannelRequest) -> dict:
    out: dict = {}
    if "apns_voip_sandbox_channel_request" in value:
        import capo_pinpoint.types.apns_voip_sandbox_channel_request

        out["APNSVoipSandboxChannelRequest"] = (
            capo_pinpoint.types.apns_voip_sandbox_channel_request._serialize_json(
                value["apns_voip_sandbox_channel_request"]
            )
        )
    return out
