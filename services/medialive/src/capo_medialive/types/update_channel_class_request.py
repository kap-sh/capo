"""Generated from Smithy shape ``com.amazonaws.medialive#UpdateChannelClassRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_output_destination
    import capo_medialive.types.__string
    import capo_medialive.types.channel_class


class UpdateChannelClassRequest(TypedDict, closed=True):
    channel_class: NotRequired["capo_medialive.types.channel_class.ChannelClass"]
    """The channel class that you wish to update this channel to use."""
    channel_id: "capo_medialive.types.__string.__string"
    """Channel Id of the channel whose class should be updated."""
    destinations: NotRequired[
        "capo_medialive.types.__list_of_output_destination.__listOfOutputDestination"
    ]
    """A list of output destinations for this channel."""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateChannelClassRequest) -> dict:
    out: dict = {}
    if "channel_class" in value:
        import capo_medialive.types.channel_class

        out["channelClass"] = capo_medialive.types.channel_class._serialize_json(
            value["channel_class"]
        )
    if "destinations" in value:
        import capo_medialive.types.__list_of_output_destination

        out["destinations"] = (
            capo_medialive.types.__list_of_output_destination._serialize_json(
                value["destinations"]
            )
        )
    return out
