"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#NotificationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.channels


class NotificationConfiguration(TypedDict, closed=True):
    channels: NotRequired["capo_codeguruprofiler.types.channels.Channels"]
    """<p>List of up to two channels to be used for sending notifications for events detected from the application profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NotificationConfiguration:
    out: NotificationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("channels") is not None:
        import capo_codeguruprofiler.types.channels

        out["channels"] = capo_codeguruprofiler.types.channels._deserialize_json(
            data["channels"]
        )
    return out
