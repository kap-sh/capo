"""Generated from Smithy shape ``com.amazonaws.memorydb#ServiceUpdateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.string


class ServiceUpdateRequest(TypedDict, closed=True):
    service_update_name_to_apply: NotRequired["capo_memorydb.types.string.String"]
    """<p>The unique ID of the service update</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServiceUpdateRequest) -> dict:
    out: dict = {}
    if "service_update_name_to_apply" in value:
        out["ServiceUpdateNameToApply"] = value["service_update_name_to_apply"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ServiceUpdateRequest) -> dict:
    out: dict = {}
    if "service_update_name_to_apply" in value:
        out["ServiceUpdateNameToApply"] = value["service_update_name_to_apply"]
    return out
