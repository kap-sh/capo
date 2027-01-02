"""Generated from Smithy shape ``com.amazonaws.ec2#CreateCapacityManagerDataExportResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.capacity_manager_data_export_id


class CreateCapacityManagerDataExportResult(TypedDict, closed=True):
    capacity_manager_data_export_id: NotRequired[
        "capo_ec2.types.capacity_manager_data_export_id.CapacityManagerDataExportId"
    ]
    """<p> The unique identifier for the created data export configuration. Use this ID to reference the export in other API calls. </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateCapacityManagerDataExportResult:
    out: CreateCapacityManagerDataExportResult = {}  # type: ignore[typeddict-item]
    child_capacity_manager_data_export_id = el.find("capacityManagerDataExportId")
    if child_capacity_manager_data_export_id is not None:
        out["capacity_manager_data_export_id"] = str(
            child_capacity_manager_data_export_id.text or ""
        )
    return out
