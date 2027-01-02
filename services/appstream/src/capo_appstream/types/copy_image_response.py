"""Generated from Smithy shape ``com.amazonaws.appstream#CopyImageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.name


class CopyImageResponse(TypedDict, closed=True):
    destination_image_name: NotRequired["capo_appstream.types.name.Name"]
    """<p>The name of the destination image.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CopyImageResponse:
    out: CopyImageResponse = {}  # type: ignore[typeddict-item]
    if data.get("DestinationImageName") is not None:
        out["destination_image_name"] = data["DestinationImageName"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CopyImageResponse:
    out: CopyImageResponse = {}  # type: ignore[typeddict-item]
    if data.get("DestinationImageName") is not None:
        out["destination_image_name"] = data["DestinationImageName"]
    return out
