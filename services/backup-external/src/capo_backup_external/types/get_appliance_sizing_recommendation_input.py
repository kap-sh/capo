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
def serialize_json(value: GetApplianceSizingRecommendationInput) -> dict:
    out: dict = {}
    import capo_backup_external.types.sizing_workload_list

    out["Workloads"] = capo_backup_external.types.sizing_workload_list.serialize_json(
        value["workloads"]
    )
    out["ProjectionYears"] = value["projection_years"]
    if "node_fault_tolerance" in value:
        out["NodeFaultTolerance"] = value["node_fault_tolerance"]
    import capo_backup_external.types.sizing_node_type

    out["NodeType"] = capo_backup_external.types.sizing_node_type.serialize_json(
        value["node_type"]
    )
    return out


def deserialize_json(data: dict) -> GetApplianceSizingRecommendationInput:
    out: GetApplianceSizingRecommendationInput = {}  # type: ignore[typeddict-item]
    if data.get("Workloads") is not None:
        import capo_backup_external.types.sizing_workload_list

        out["workloads"] = (
            capo_backup_external.types.sizing_workload_list.deserialize_json(
                data["Workloads"]
            )
        )
    else:
        out["workloads"] = []
    if data.get("ProjectionYears") is not None:
        out["projection_years"] = data["ProjectionYears"]
    else:
        out["projection_years"] = 0
    if data.get("NodeFaultTolerance") is not None:
        out["node_fault_tolerance"] = data["NodeFaultTolerance"]
    if data.get("NodeType") is not None:
        import capo_backup_external.types.sizing_node_type

        out["node_type"] = capo_backup_external.types.sizing_node_type.deserialize_json(
            data["NodeType"]
        )
    else:
        import typing

        out["node_type"] = typing.cast(
            "capo_backup_external.types.sizing_node_type.SizingNodeType", ""
        )
    return out
