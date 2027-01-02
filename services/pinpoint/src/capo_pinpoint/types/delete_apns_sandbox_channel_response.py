"""Generated from Smithy shape ``com.amazonaws.pinpoint#DeleteApnsSandboxChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.apns_sandbox_channel_response


class DeleteApnsSandboxChannelResponse(TypedDict, closed=True):
    apns_sandbox_channel_response: NotRequired[
        "capo_pinpoint.types.apns_sandbox_channel_response.APNSSandboxChannelResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteApnsSandboxChannelResponse:
    out: DeleteApnsSandboxChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("APNSSandboxChannelResponse") is not None:
        import capo_pinpoint.types.apns_sandbox_channel_response

        out["apns_sandbox_channel_response"] = (
            capo_pinpoint.types.apns_sandbox_channel_response._deserialize_json(
                data["APNSSandboxChannelResponse"]
            )
        )
    return out
