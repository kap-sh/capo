"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#GetDataEndpointOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.data_endpoint


class GetDataEndpointOutput(TypedDict, closed=True):
    data_endpoint: NotRequired["capo_kinesis_video.types.data_endpoint.DataEndpoint"]
    """<p>The endpoint value. To read data from the stream or to write data to it, specify this endpoint in your application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataEndpointOutput:
    out: GetDataEndpointOutput = {}  # type: ignore[typeddict-item]
    if data.get("DataEndpoint") is not None:
        out["data_endpoint"] = data["DataEndpoint"]
    return out
