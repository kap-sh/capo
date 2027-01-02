"""Generated from Smithy shape ``com.amazonaws.memorydb#PendingModifiedServiceUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.service_update_status
    import capo_memorydb.types.string


class PendingModifiedServiceUpdate(TypedDict, closed=True):
    service_update_name: NotRequired["capo_memorydb.types.string.String"]
    """<p>The unique ID of the service update</p>"""
    status: NotRequired["capo_memorydb.types.service_update_status.ServiceUpdateStatus"]
    """<p>The status of the service update</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PendingModifiedServiceUpdate:
    out: PendingModifiedServiceUpdate = {}  # type: ignore[typeddict-item]
    if data.get("ServiceUpdateName") is not None:
        out["service_update_name"] = data["ServiceUpdateName"]
    if data.get("Status") is not None:
        import capo_memorydb.types.service_update_status

        out["status"] = (
            capo_memorydb.types.service_update_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> PendingModifiedServiceUpdate:
    out: PendingModifiedServiceUpdate = {}  # type: ignore[typeddict-item]
    if data.get("ServiceUpdateName") is not None:
        out["service_update_name"] = data["ServiceUpdateName"]
    if data.get("Status") is not None:
        import capo_memorydb.types.service_update_status

        out["status"] = capo_memorydb.types.service_update_status._deserialize_cbor(
            data["Status"]
        )
    return out
