"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#GetOriginEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_mediapackagev2.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_mediapackagev2.types.container_type
    import capo_mediapackagev2.types.entity_tag
    import capo_mediapackagev2.types.force_endpoint_error_configuration
    import capo_mediapackagev2.types.get_dash_manifests
    import capo_mediapackagev2.types.get_hls_manifests
    import capo_mediapackagev2.types.get_low_latency_hls_manifests
    import capo_mediapackagev2.types.get_mss_manifests
    import capo_mediapackagev2.types.resource_description
    import capo_mediapackagev2.types.resource_name
    import capo_mediapackagev2.types.segment
    import capo_mediapackagev2.types.stream_name_output_mode
    import capo_mediapackagev2.types.tag_map
    import capo_mediapackagev2.types.uri_separator


class GetOriginEndpointResponse(TypedDict, closed=True):
    arn: "str"
    """<p>The Amazon Resource Name (ARN) associated with the resource.</p>"""
    channel_group_name: "capo_mediapackagev2.types.resource_name.ResourceName"
    """<p>The name that describes the channel group. The name is the primary identifier for the channel group, and must be unique for your account in the AWS Region.</p>"""
    channel_name: "capo_mediapackagev2.types.resource_name.ResourceName"
    """<p>The name that describes the channel. The name is the primary identifier for the channel, and must be unique for your account in the AWS Region and channel group.</p>"""
    origin_endpoint_name: "capo_mediapackagev2.types.resource_name.ResourceName"
    """<p>The name that describes the origin endpoint. The name is the primary identifier for the origin endpoint, and and must be unique for your account in the AWS Region and channel.</p>"""
    container_type: "capo_mediapackagev2.types.container_type.ContainerType"
    """<p>The type of container attached to this origin endpoint.</p>"""
    segment: "capo_mediapackagev2.types.segment.Segment"
    created_at: "datetime.datetime"
    """<p>The date and time the origin endpoint was created.</p>"""
    modified_at: "datetime.datetime"
    """<p>The date and time the origin endpoint was modified.</p>"""
    reset_at: NotRequired["datetime.datetime"]
    """<p>The time that the origin endpoint was last reset.</p>"""
    description: NotRequired[
        "capo_mediapackagev2.types.resource_description.ResourceDescription"
    ]
    """<p>The description for your origin endpoint.</p>"""
    startover_window_seconds: NotRequired["int"]
    """<p>The size of the window (in seconds) to create a window of the live stream that's available for on-demand viewing. Viewers can start-over or catch-up on content that falls within the window.</p>"""
    hls_manifests: NotRequired[
        "capo_mediapackagev2.types.get_hls_manifests.GetHlsManifests"
    ]
    """<p>An HTTP live streaming (HLS) manifest configuration.</p>"""
    low_latency_hls_manifests: NotRequired[
        "capo_mediapackagev2.types.get_low_latency_hls_manifests.GetLowLatencyHlsManifests"
    ]
    """<p>A low-latency HLS manifest configuration.</p>"""
    dash_manifests: NotRequired[
        "capo_mediapackagev2.types.get_dash_manifests.GetDashManifests"
    ]
    """<p>A DASH manifest configuration.</p>"""
    mss_manifests: NotRequired[
        "capo_mediapackagev2.types.get_mss_manifests.GetMssManifests"
    ]
    """<p>The Microsoft Smooth Streaming (MSS) manifest configurations associated with this origin endpoint.</p>"""
    force_endpoint_error_configuration: NotRequired[
        "capo_mediapackagev2.types.force_endpoint_error_configuration.ForceEndpointErrorConfiguration"
    ]
    """<p>The failover settings for the endpoint.</p>"""
    uri_separator: NotRequired["capo_mediapackagev2.types.uri_separator.UriSeparator"]
    """<p>The separator character used in generated URIs for this origin endpoint.</p>"""
    stream_name_output_mode: NotRequired[
        "capo_mediapackagev2.types.stream_name_output_mode.StreamNameOutputMode"
    ]
    """<p>The output mode for stream names in egress manifests for this origin endpoint.</p>"""
    e_tag: NotRequired["capo_mediapackagev2.types.entity_tag.EntityTag"]
    """<p>The current Entity Tag (ETag) associated with this resource. The entity tag can be used to safely make concurrent updates to the resource.</p>"""
    tags: NotRequired["capo_mediapackagev2.types.tag_map.TagMap"]
    """<p>The comma-separated list of tag key:value pairs assigned to the origin endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetOriginEndpointResponse:
    out: GetOriginEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("ChannelGroupName") is not None:
        out["channel_group_name"] = data["ChannelGroupName"]
    else:
        out["channel_group_name"] = ""
    if data.get("ChannelName") is not None:
        out["channel_name"] = data["ChannelName"]
    else:
        out["channel_name"] = ""
    if data.get("OriginEndpointName") is not None:
        out["origin_endpoint_name"] = data["OriginEndpointName"]
    else:
        out["origin_endpoint_name"] = ""
    if data.get("ContainerType") is not None:
        import capo_mediapackagev2.types.container_type

        out["container_type"] = (
            capo_mediapackagev2.types.container_type._deserialize_json(
                data["ContainerType"]
            )
        )
    else:
        import typing

        out["container_type"] = typing.cast(
            "capo_mediapackagev2.types.container_type.ContainerType", ""
        )
    if data.get("Segment") is not None:
        import capo_mediapackagev2.types.segment

        out["segment"] = capo_mediapackagev2.types.segment._deserialize_json(
            data["Segment"]
        )
    else:
        raise DeserializationError("GetOriginEndpointResponse.segment required")
    if data.get("CreatedAt") is not None:
        import capo_mediapackagev2.types._prelude.timestamp

        out["created_at"] = (
            capo_mediapackagev2.types._prelude.timestamp._deserialize_json(
                data["CreatedAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("ModifiedAt") is not None:
        import capo_mediapackagev2.types._prelude.timestamp

        out["modified_at"] = (
            capo_mediapackagev2.types._prelude.timestamp._deserialize_json(
                data["ModifiedAt"]
            )
        )
    else:
        import datetime

        out["modified_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("ResetAt") is not None:
        import capo_mediapackagev2.types._prelude.timestamp

        out["reset_at"] = (
            capo_mediapackagev2.types._prelude.timestamp._deserialize_json(
                data["ResetAt"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("StartoverWindowSeconds") is not None:
        out["startover_window_seconds"] = data["StartoverWindowSeconds"]
    if data.get("HlsManifests") is not None:
        import capo_mediapackagev2.types.get_hls_manifests

        out["hls_manifests"] = (
            capo_mediapackagev2.types.get_hls_manifests._deserialize_json(
                data["HlsManifests"]
            )
        )
    if data.get("LowLatencyHlsManifests") is not None:
        import capo_mediapackagev2.types.get_low_latency_hls_manifests

        out["low_latency_hls_manifests"] = (
            capo_mediapackagev2.types.get_low_latency_hls_manifests._deserialize_json(
                data["LowLatencyHlsManifests"]
            )
        )
    if data.get("DashManifests") is not None:
        import capo_mediapackagev2.types.get_dash_manifests

        out["dash_manifests"] = (
            capo_mediapackagev2.types.get_dash_manifests._deserialize_json(
                data["DashManifests"]
            )
        )
    if data.get("MssManifests") is not None:
        import capo_mediapackagev2.types.get_mss_manifests

        out["mss_manifests"] = (
            capo_mediapackagev2.types.get_mss_manifests._deserialize_json(
                data["MssManifests"]
            )
        )
    if data.get("ForceEndpointErrorConfiguration") is not None:
        import capo_mediapackagev2.types.force_endpoint_error_configuration

        out["force_endpoint_error_configuration"] = (
            capo_mediapackagev2.types.force_endpoint_error_configuration._deserialize_json(
                data["ForceEndpointErrorConfiguration"]
            )
        )
    if data.get("UriSeparator") is not None:
        import capo_mediapackagev2.types.uri_separator

        out["uri_separator"] = (
            capo_mediapackagev2.types.uri_separator._deserialize_json(
                data["UriSeparator"]
            )
        )
    if data.get("StreamNameOutputMode") is not None:
        import capo_mediapackagev2.types.stream_name_output_mode

        out["stream_name_output_mode"] = (
            capo_mediapackagev2.types.stream_name_output_mode._deserialize_json(
                data["StreamNameOutputMode"]
            )
        )
    if data.get("ETag") is not None:
        out["e_tag"] = data["ETag"]
    if data.get("Tags") is not None:
        import capo_mediapackagev2.types.tag_map

        out["tags"] = capo_mediapackagev2.types.tag_map._deserialize_json(data["Tags"])
    return out
