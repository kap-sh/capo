"""Generated from Smithy shape ``com.amazonaws.mediapackage#UpdateOriginEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage.types.__integer
    import capo_mediapackage.types.__list_of__string
    import capo_mediapackage.types.__string
    import capo_mediapackage.types.authorization
    import capo_mediapackage.types.cmaf_package_create_or_update_parameters
    import capo_mediapackage.types.dash_package
    import capo_mediapackage.types.hls_package
    import capo_mediapackage.types.mss_package
    import capo_mediapackage.types.origination


class UpdateOriginEndpointRequest(TypedDict, closed=True):
    authorization: NotRequired["capo_mediapackage.types.authorization.Authorization"]
    cmaf_package: NotRequired[
        "capo_mediapackage.types.cmaf_package_create_or_update_parameters.CmafPackageCreateOrUpdateParameters"
    ]
    dash_package: NotRequired["capo_mediapackage.types.dash_package.DashPackage"]
    description: NotRequired["capo_mediapackage.types.__string.__string"]
    """A short text description of the OriginEndpoint."""
    hls_package: NotRequired["capo_mediapackage.types.hls_package.HlsPackage"]
    id: "capo_mediapackage.types.__string.__string"
    """The ID of the OriginEndpoint to update."""
    manifest_name: NotRequired["capo_mediapackage.types.__string.__string"]
    """A short string that will be appended to the end of the Endpoint URL."""
    mss_package: NotRequired["capo_mediapackage.types.mss_package.MssPackage"]
    origination: NotRequired["capo_mediapackage.types.origination.Origination"]
    """Control whether origination of video is allowed for this OriginEndpoint. If set to ALLOW, the OriginEndpoint may by requested, pursuant to any other form of access control. If set to DENY, the OriginEndpoint may not be requested. This can be helpful for Live to VOD harvesting, or for temporarily disabling origination"""
    startover_window_seconds: NotRequired["capo_mediapackage.types.__integer.__integer"]
    """Maximum duration (in seconds) of content to retain for startover playback. If not specified, startover playback will be disabled for the OriginEndpoint."""
    time_delay_seconds: NotRequired["capo_mediapackage.types.__integer.__integer"]
    """Amount of delay (in seconds) to enforce on the playback of live content. If not specified, there will be no time delay in effect for the OriginEndpoint."""
    whitelist: NotRequired["capo_mediapackage.types.__list_of__string.__listOf__string"]
    """A list of source IP CIDR blocks that will be allowed to access the OriginEndpoint."""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateOriginEndpointRequest) -> dict:
    out: dict = {}
    if "authorization" in value:
        import capo_mediapackage.types.authorization

        out["authorization"] = capo_mediapackage.types.authorization._serialize_json(
            value["authorization"]
        )
    if "cmaf_package" in value:
        import capo_mediapackage.types.cmaf_package_create_or_update_parameters

        out["cmafPackage"] = (
            capo_mediapackage.types.cmaf_package_create_or_update_parameters._serialize_json(
                value["cmaf_package"]
            )
        )
    if "dash_package" in value:
        import capo_mediapackage.types.dash_package

        out["dashPackage"] = capo_mediapackage.types.dash_package._serialize_json(
            value["dash_package"]
        )
    if "description" in value:
        out["description"] = value["description"]
    if "hls_package" in value:
        import capo_mediapackage.types.hls_package

        out["hlsPackage"] = capo_mediapackage.types.hls_package._serialize_json(
            value["hls_package"]
        )
    if "manifest_name" in value:
        out["manifestName"] = value["manifest_name"]
    if "mss_package" in value:
        import capo_mediapackage.types.mss_package

        out["mssPackage"] = capo_mediapackage.types.mss_package._serialize_json(
            value["mss_package"]
        )
    if "origination" in value:
        import capo_mediapackage.types.origination

        out["origination"] = capo_mediapackage.types.origination._serialize_json(
            value["origination"]
        )
    if "startover_window_seconds" in value:
        out["startoverWindowSeconds"] = value["startover_window_seconds"]
    if "time_delay_seconds" in value:
        out["timeDelaySeconds"] = value["time_delay_seconds"]
    if "whitelist" in value:
        import capo_mediapackage.types.__list_of__string

        out["whitelist"] = capo_mediapackage.types.__list_of__string._serialize_json(
            value["whitelist"]
        )
    return out
