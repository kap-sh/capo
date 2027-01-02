"""Generated from Smithy shape ``com.amazonaws.pinpoint#DeleteBaiduChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.baidu_channel_response


class DeleteBaiduChannelResponse(TypedDict, closed=True):
    baidu_channel_response: NotRequired[
        "capo_pinpoint.types.baidu_channel_response.BaiduChannelResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteBaiduChannelResponse:
    out: DeleteBaiduChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("BaiduChannelResponse") is not None:
        import capo_pinpoint.types.baidu_channel_response

        out["baidu_channel_response"] = (
            capo_pinpoint.types.baidu_channel_response._deserialize_json(
                data["BaiduChannelResponse"]
            )
        )
    return out
