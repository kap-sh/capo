"""Generated from Smithy shape ``com.amazonaws.mediaconnect#MediaStreamSourceConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_input_configuration_request
    import capo_mediaconnect.types.encoding_name


class MediaStreamSourceConfigurationRequest(TypedDict, closed=True):
    encoding_name: NotRequired["capo_mediaconnect.types.encoding_name.EncodingName"]
    """<p>The format that was used to encode the data. For ancillary data streams, set the encoding name to smpte291. For audio streams, set the encoding name to pcm. For video, 2110 streams, set the encoding name to raw. For video, JPEG XS streams, set the encoding name to jxsv. </p>"""
    input_configurations: NotRequired[
        "capo_mediaconnect.types.__list_of_input_configuration_request.__listOfInputConfigurationRequest"
    ]
    """<p>The media streams that you want to associate with the source. </p>"""
    media_stream_name: NotRequired["str"]
    """<p>The name of the media stream. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MediaStreamSourceConfigurationRequest) -> dict:
    out: dict = {}
    if "encoding_name" in value:
        import capo_mediaconnect.types.encoding_name

        out["encodingName"] = capo_mediaconnect.types.encoding_name._serialize_json(
            value["encoding_name"]
        )
    if "input_configurations" in value:
        import capo_mediaconnect.types.__list_of_input_configuration_request

        out["inputConfigurations"] = (
            capo_mediaconnect.types.__list_of_input_configuration_request._serialize_json(
                value["input_configurations"]
            )
        )
    if "media_stream_name" in value:
        out["mediaStreamName"] = value["media_stream_name"]
    return out
