"""Generated from Smithy shape ``com.amazonaws.fms#DeleteResourceSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_fms.types.base62_id


class DeleteResourceSetRequest(TypedDict, closed=True):
    identifier: "capo_fms.types.base62_id.Base62Id"
    """<p>A unique identifier for the resource set, used in a request to refer to the resource set.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteResourceSetRequest) -> dict:
    out: dict = {}
    out["Identifier"] = value["identifier"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteResourceSetRequest) -> dict:
    out: dict = {}
    out["Identifier"] = value["identifier"]
    return out
