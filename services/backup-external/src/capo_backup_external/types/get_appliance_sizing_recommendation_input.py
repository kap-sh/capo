"""Generated from Smithy shape ``com.amazonaws.backupexternal#GetApplianceSizingRecommendationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.sizing_node_type
    import capo_backup_external.types.sizing_workload_list


class GetApplianceSizingRecommendationInput(TypedDict, closed=True):
    workloads: "capo_backup_external.types.sizing_workload_list.SizingWorkloadList"
    """The workloads for which to calculate appliance sizing recommendations."""
    projection_years: "int"
    """The number of years for which to calculate appliance sizing projections."""
    node_fault_tolerance: NotRequired["int"]
    """The number of node failures that the appliance can tolerate."""
    node_type: "capo_backup_external.types.sizing_node_type.SizingNodeType"
    """The type of appliance node to use in the sizing calculation."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetApplianceSizingRecommendationInput) -> dict:
    out: dict = {}
    import capo_backup_external.types.sizing_workload_list

    out["Workloads"] = capo_backup_external.types.sizing_workload_list._serialize_json(
        value["workloads"]
    )
    out["ProjectionYears"] = value["projection_years"]
    if "node_fault_tolerance" in value:
        out["NodeFaultTolerance"] = value["node_fault_tolerance"]
    import capo_backup_external.types.sizing_node_type

    out["NodeType"] = capo_backup_external.types.sizing_node_type._serialize_json(
        value["node_type"]
    )
    return out
