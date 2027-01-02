"""Generated from Smithy shape ``com.amazonaws.translate#GetParallelDataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_translate.types.resource_name


class GetParallelDataRequest(TypedDict, closed=True):
    name: "capo_translate.types.resource_name.ResourceName"
    """<p>The name of the parallel data resource that is being retrieved.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetParallelDataRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetParallelDataRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out
