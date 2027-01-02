"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#AppInstanceUserMembershipSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.channel_membership_type
    import capo_chime_sdk_messaging.types.sub_channel_id
    import capo_chime_sdk_messaging.types.timestamp


class AppInstanceUserMembershipSummary(TypedDict, closed=True):
    type: NotRequired[
        "capo_chime_sdk_messaging.types.channel_membership_type.ChannelMembershipType"
    ]
    """<p>The type of <code>ChannelMembership</code>.</p>"""
    read_marker_timestamp: NotRequired[
        "capo_chime_sdk_messaging.types.timestamp.Timestamp"
    ]
    """<p>The time at which an <code>AppInstanceUser</code> last marked a channel as read.</p>"""
    sub_channel_id: NotRequired[
        "capo_chime_sdk_messaging.types.sub_channel_id.SubChannelId"
    ]
    """<p>The ID of the SubChannel that the <code>AppInstanceUser</code> is a member of.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AppInstanceUserMembershipSummary:
    out: AppInstanceUserMembershipSummary = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_chime_sdk_messaging.types.channel_membership_type

        out["type"] = (
            capo_chime_sdk_messaging.types.channel_membership_type._deserialize_json(
                data["Type"]
            )
        )
    if data.get("ReadMarkerTimestamp") is not None:
        import capo_chime_sdk_messaging.types.timestamp

        out["read_marker_timestamp"] = (
            capo_chime_sdk_messaging.types.timestamp._deserialize_json(
                data["ReadMarkerTimestamp"]
            )
        )
    if data.get("SubChannelId") is not None:
        out["sub_channel_id"] = data["SubChannelId"]
    return out
