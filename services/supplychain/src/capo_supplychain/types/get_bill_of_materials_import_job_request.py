"""Generated from Smithy shape ``com.amazonaws.supplychain#GetBillOfMaterialsImportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_supplychain.types.uuid


class GetBillOfMaterialsImportJobRequest(TypedDict, closed=True):
    instance_id: "capo_supplychain.types.uuid.UUID"
    """<p>The AWS Supply Chain instance identifier.</p>"""
    job_id: "capo_supplychain.types.uuid.UUID"
    """<p>The BillOfMaterialsImportJob identifier.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetBillOfMaterialsImportJobRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetBillOfMaterialsImportJobRequest:
    out: GetBillOfMaterialsImportJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("instanceId") is not None:
        out["instance_id"] = data["instanceId"]
    else:
        out["instance_id"] = ""
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    else:
        out["job_id"] = ""
    return out
