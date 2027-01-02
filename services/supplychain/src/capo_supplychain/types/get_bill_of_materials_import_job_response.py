"""Generated from Smithy shape ``com.amazonaws.supplychain#GetBillOfMaterialsImportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_supplychain.errors import DeserializationError

if TYPE_CHECKING:
    import capo_supplychain.types.bill_of_materials_import_job


class GetBillOfMaterialsImportJobResponse(TypedDict, closed=True):
    job: "capo_supplychain.types.bill_of_materials_import_job.BillOfMaterialsImportJob"
    """<p>The BillOfMaterialsImportJob.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBillOfMaterialsImportJobResponse:
    out: GetBillOfMaterialsImportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("job") is not None:
        import capo_supplychain.types.bill_of_materials_import_job

        out["job"] = (
            capo_supplychain.types.bill_of_materials_import_job._deserialize_json(
                data["job"]
            )
        )
    else:
        raise DeserializationError("GetBillOfMaterialsImportJobResponse.job required")
    return out
