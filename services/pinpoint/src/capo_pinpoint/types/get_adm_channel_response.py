"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetAdmChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.adm_channel_response


class GetAdmChannelResponse(TypedDict, closed=True):
    adm_channel_response: NotRequired[
        "capo_pinpoint.types.adm_channel_response.ADMChannelResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAdmChannelResponse:
    out: GetAdmChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("ADMChannelResponse") is not None:
        import capo_pinpoint.types.adm_channel_response

        out["adm_channel_response"] = (
            capo_pinpoint.types.adm_channel_response._deserialize_json(
                data["ADMChannelResponse"]
            )
        )
    return out
