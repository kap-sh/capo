"""Generated from Smithy shape ``com.amazonaws.appstream#StopImageBuilderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.string


class StopImageBuilderRequest(TypedDict, closed=True):
    name: NotRequired["capo_appstream.types.string.String"]
    """<p>The name of the image builder.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopImageBuilderRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StopImageBuilderRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out
