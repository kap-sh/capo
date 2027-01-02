"""Generated from Smithy shape ``com.amazonaws.medialive#ListChannelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_channel_summary
    import capo_medialive.types.__string


class ListChannelsResponse(TypedDict, closed=True):
    channels: NotRequired[
        "capo_medialive.types.__list_of_channel_summary.__listOfChannelSummary"
    ]
    next_token: NotRequired["capo_medialive.types.__string.__string"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListChannelsResponse:
    out: ListChannelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("channels") is not None:
        import capo_medialive.types.__list_of_channel_summary

        out["channels"] = (
            capo_medialive.types.__list_of_channel_summary._deserialize_json(
                data["channels"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
