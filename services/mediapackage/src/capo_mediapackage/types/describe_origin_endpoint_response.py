"""Generated from Smithy shape ``com.amazonaws.mediapackage#DescribeOriginEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage.types.__integer
    import capo_mediapackage.types.__list_of__string
    import capo_mediapackage.types.__string
    import capo_mediapackage.types.authorization
    import capo_mediapackage.types.cmaf_package
    import capo_mediapackage.types.dash_package
    import capo_mediapackage.types.hls_package
    import capo_mediapackage.types.mss_package
    import capo_mediapackage.types.origination
    import capo_mediapackage.types.tags


class DescribeOriginEndpointResponse(TypedDict, closed=True):
    arn: NotRequired["capo_mediapackage.types.__string.__string"]
    """The Amazon Resource Name (ARN) assigned to the OriginEndpoint."""
    authorization: NotRequired["capo_mediapackage.types.authorization.Authorization"]
    channel_id: NotRequired["capo_mediapackage.types.__string.__string"]
    """The ID of the Channel the OriginEndpoint is associated with."""
    cmaf_package: NotRequired["capo_mediapackage.types.cmaf_package.CmafPackage"]
    created_at: NotRequired["capo_mediapackage.types.__string.__string"]
    """The date and time the OriginEndpoint was created."""
    dash_package: NotRequired["capo_mediapackage.types.dash_package.DashPackage"]
    description: NotRequired["capo_mediapackage.types.__string.__string"]
    """A short text description of the OriginEndpoint."""
    hls_package: NotRequired["capo_mediapackage.types.hls_package.HlsPackage"]
    id: NotRequired["capo_mediapackage.types.__string.__string"]
    """The ID of the OriginEndpoint."""
    manifest_name: NotRequired["capo_mediapackage.types.__string.__string"]
    """A short string appended to the end of the OriginEndpoint URL."""
    mss_package: NotRequired["capo_mediapackage.types.mss_package.MssPackage"]
    origination: NotRequired["capo_mediapackage.types.origination.Origination"]
    """Control whether origination of video is allowed for this OriginEndpoint. If set to ALLOW, the OriginEndpoint may by requested, pursuant to any other form of access control. If set to DENY, the OriginEndpoint may not be requested. This can be helpful for Live to VOD harvesting, or for temporarily disabling origination"""
    startover_window_seconds: NotRequired["capo_mediapackage.types.__integer.__integer"]
    """Maximum duration (seconds) of content to retain for startover playback. If not specified, startover playback will be disabled for the OriginEndpoint."""
    tags: NotRequired["capo_mediapackage.types.tags.Tags"]
    time_delay_seconds: NotRequired["capo_mediapackage.types.__integer.__integer"]
    """Amount of delay (seconds) to enforce on the playback of live content. If not specified, there will be no time delay in effect for the OriginEndpoint."""
    url: NotRequired["capo_mediapackage.types.__string.__string"]
    """The URL of the packaged OriginEndpoint for consumption."""
    whitelist: NotRequired["capo_mediapackage.types.__list_of__string.__listOf__string"]
    """A list of source IP CIDR blocks that will be allowed to access the OriginEndpoint."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeOriginEndpointResponse:
    out: DescribeOriginEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("authorization") is not None:
        import capo_mediapackage.types.authorization

        out["authorization"] = capo_mediapackage.types.authorization._deserialize_json(
            data["authorization"]
        )
    if data.get("channelId") is not None:
        out["channel_id"] = data["channelId"]
    if data.get("cmafPackage") is not None:
        import capo_mediapackage.types.cmaf_package

        out["cmaf_package"] = capo_mediapackage.types.cmaf_package._deserialize_json(
            data["cmafPackage"]
        )
    if data.get("createdAt") is not None:
        out["created_at"] = data["createdAt"]
    if data.get("dashPackage") is not None:
        import capo_mediapackage.types.dash_package

        out["dash_package"] = capo_mediapackage.types.dash_package._deserialize_json(
            data["dashPackage"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("hlsPackage") is not None:
        import capo_mediapackage.types.hls_package

        out["hls_package"] = capo_mediapackage.types.hls_package._deserialize_json(
            data["hlsPackage"]
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("manifestName") is not None:
        out["manifest_name"] = data["manifestName"]
    if data.get("mssPackage") is not None:
        import capo_mediapackage.types.mss_package

        out["mss_package"] = capo_mediapackage.types.mss_package._deserialize_json(
            data["mssPackage"]
        )
    if data.get("origination") is not None:
        import capo_mediapackage.types.origination

        out["origination"] = capo_mediapackage.types.origination._deserialize_json(
            data["origination"]
        )
    if data.get("startoverWindowSeconds") is not None:
        out["startover_window_seconds"] = data["startoverWindowSeconds"]
    if data.get("tags") is not None:
        import capo_mediapackage.types.tags

        out["tags"] = capo_mediapackage.types.tags._deserialize_json(data["tags"])
    if data.get("timeDelaySeconds") is not None:
        out["time_delay_seconds"] = data["timeDelaySeconds"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    if data.get("whitelist") is not None:
        import capo_mediapackage.types.__list_of__string

        out["whitelist"] = capo_mediapackage.types.__list_of__string._deserialize_json(
            data["whitelist"]
        )
    return out
