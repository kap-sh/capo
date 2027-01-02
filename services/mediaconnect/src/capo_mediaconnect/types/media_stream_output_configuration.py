"""Generated from Smithy shape ``com.amazonaws.mediaconnect#MediaStreamOutputConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_destination_configuration
    import capo_mediaconnect.types.encoding_name
    import capo_mediaconnect.types.encoding_parameters


class MediaStreamOutputConfiguration(TypedDict, closed=True):
    destination_configurations: NotRequired[
        "capo_mediaconnect.types.__list_of_destination_configuration.__listOfDestinationConfiguration"
    ]
    """<p> The transport parameters that are associated with each outbound media stream.</p>"""
    encoding_name: NotRequired["capo_mediaconnect.types.encoding_name.EncodingName"]
    """<p> The format that was used to encode the data. For ancillary data streams, set the encoding name to smpte291. For audio streams, set the encoding name to pcm. For video, 2110 streams, set the encoding name to raw. For video, JPEG XS streams, set the encoding name to jxsv.</p>"""
    encoding_parameters: NotRequired[
        "capo_mediaconnect.types.encoding_parameters.EncodingParameters"
    ]
    """<p>A collection of parameters that determine how MediaConnect will convert the content. These fields only apply to outputs on flows that have a CDI source. </p>"""
    media_stream_name: NotRequired["str"]
    """<p> The name of the media stream.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MediaStreamOutputConfiguration:
    out: MediaStreamOutputConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("destinationConfigurations") is not None:
        import capo_mediaconnect.types.__list_of_destination_configuration

        out["destination_configurations"] = (
            capo_mediaconnect.types.__list_of_destination_configuration._deserialize_json(
                data["destinationConfigurations"]
            )
        )
    if data.get("encodingName") is not None:
        import capo_mediaconnect.types.encoding_name

        out["encoding_name"] = capo_mediaconnect.types.encoding_name._deserialize_json(
            data["encodingName"]
        )
    if data.get("encodingParameters") is not None:
        import capo_mediaconnect.types.encoding_parameters

        out["encoding_parameters"] = (
            capo_mediaconnect.types.encoding_parameters._deserialize_json(
                data["encodingParameters"]
            )
        )
    if data.get("mediaStreamName") is not None:
        out["media_stream_name"] = data["mediaStreamName"]
    return out
