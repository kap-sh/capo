"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#RemoveNotificationChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.notification_configuration


class RemoveNotificationChannelResponse(TypedDict, closed=True):
    notification_configuration: NotRequired[
        "capo_codeguruprofiler.types.notification_configuration.NotificationConfiguration"
    ]
    """<p>The new notification configuration for this profiling group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RemoveNotificationChannelResponse:
    out: RemoveNotificationChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("notificationConfiguration") is not None:
        import capo_codeguruprofiler.types.notification_configuration

        out["notification_configuration"] = (
            capo_codeguruprofiler.types.notification_configuration._deserialize_json(
                data["notificationConfiguration"]
            )
        )
    return out
