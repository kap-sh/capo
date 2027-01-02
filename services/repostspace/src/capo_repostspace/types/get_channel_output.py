"""Generated from Smithy shape ``com.amazonaws.repostspace#GetChannelOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_repostspace.types.channel_description
    import capo_repostspace.types.channel_id
    import capo_repostspace.types.channel_name
    import capo_repostspace.types.channel_roles
    import capo_repostspace.types.channel_status
    import capo_repostspace.types.space_id


class GetChannelOutput(TypedDict, closed=True):
    space_id: "capo_repostspace.types.space_id.SpaceId"
    """<p>The unique ID of the private re:Post.</p>"""
    channel_id: "capo_repostspace.types.channel_id.ChannelId"
    """<p>The unique ID of the private re:Post channel.</p>"""
    channel_name: "capo_repostspace.types.channel_name.ChannelName"
    """<p>The name for the channel. This must be unique per private re:Post.</p>"""
    channel_description: NotRequired[
        "capo_repostspace.types.channel_description.ChannelDescription"
    ]
    """<p>A description for the channel. This is used only to help you identify this channel.</p>"""
    create_date_time: "datetime.datetime"
    """<p>The date when the channel was created.</p>"""
    delete_date_time: NotRequired["datetime.datetime"]
    """<p>The date when the channel was deleted.</p>"""
    channel_roles: NotRequired["capo_repostspace.types.channel_roles.ChannelRoles"]
    """<p>The channel roles associated to the users and groups of the channel.</p>"""
    channel_status: "capo_repostspace.types.channel_status.ChannelStatus"
    """<p>The status pf the channel.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetChannelOutput:
    out: GetChannelOutput = {}  # type: ignore[typeddict-item]
    if data.get("spaceId") is not None:
        out["space_id"] = data["spaceId"]
    else:
        out["space_id"] = ""
    if data.get("channelId") is not None:
        out["channel_id"] = data["channelId"]
    else:
        out["channel_id"] = ""
    if data.get("channelName") is not None:
        out["channel_name"] = data["channelName"]
    else:
        out["channel_name"] = ""
    if data.get("channelDescription") is not None:
        out["channel_description"] = data["channelDescription"]
    if data.get("createDateTime") is not None:
        import datetime

        out["create_date_time"] = datetime.datetime.fromisoformat(
            data["createDateTime"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["create_date_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("deleteDateTime") is not None:
        import datetime

        out["delete_date_time"] = datetime.datetime.fromisoformat(
            data["deleteDateTime"].replace("Z", "+00:00")
        )
    if data.get("channelRoles") is not None:
        import capo_repostspace.types.channel_roles

        out["channel_roles"] = capo_repostspace.types.channel_roles._deserialize_json(
            data["channelRoles"]
        )
    if data.get("channelStatus") is not None:
        import capo_repostspace.types.channel_status

        out["channel_status"] = capo_repostspace.types.channel_status._deserialize_json(
            data["channelStatus"]
        )
    else:
        import typing

        out["channel_status"] = typing.cast(
            "capo_repostspace.types.channel_status.ChannelStatus", ""
        )
    return out


def _redact_sensitive(value: GetChannelOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "channel_name" in value:
        out["channel_name"] = "*** Sensitive Data Redacted ***"
    if "channel_description" in value:
        out["channel_description"] = "*** Sensitive Data Redacted ***"
    return out
