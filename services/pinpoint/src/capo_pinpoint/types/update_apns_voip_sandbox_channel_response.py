"""Generated from Smithy shape ``com.amazonaws.pinpoint#UpdateApnsVoipSandboxChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.apns_voip_sandbox_channel_response


class UpdateApnsVoipSandboxChannelResponse(TypedDict, closed=True):
    apns_voip_sandbox_channel_response: NotRequired[
        "capo_pinpoint.types.apns_voip_sandbox_channel_response.APNSVoipSandboxChannelResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateApnsVoipSandboxChannelResponse:
    out: UpdateApnsVoipSandboxChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("APNSVoipSandboxChannelResponse") is not None:
        import capo_pinpoint.types.apns_voip_sandbox_channel_response

        out["apns_voip_sandbox_channel_response"] = (
            capo_pinpoint.types.apns_voip_sandbox_channel_response._deserialize_json(
                data["APNSVoipSandboxChannelResponse"]
            )
        )
    return out
