"""Generated from Smithy shape ``com.amazonaws.translate#DeleteParallelDataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_translate.types.resource_name


class DeleteParallelDataRequest(TypedDict, closed=True):
    name: "capo_translate.types.resource_name.ResourceName"
    """<p>The name of the parallel data resource that is being deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteParallelDataRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteParallelDataRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out
