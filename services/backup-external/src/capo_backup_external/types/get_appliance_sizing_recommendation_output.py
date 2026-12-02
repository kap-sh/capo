"""Generated from Smithy shape ``com.amazonaws.backupexternal#GetApplianceSizingRecommendationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.sizing_projection_list


class GetApplianceSizingRecommendationOutput(TypedDict, closed=True):
    projections: (
        "capo_backup_external.types.sizing_projection_list.SizingProjectionList"
    )
    """The yearly appliance sizing projections for the specified workloads."""


# --- restJson1 ser/de ---
def serialize_json(value: GetApplianceSizingRecommendationOutput) -> dict:
    out: dict = {}
    import capo_backup_external.types.sizing_projection_list

    out["Projections"] = (
        capo_backup_external.types.sizing_projection_list.serialize_json(
            value["projections"]
        )
    )
    return out


def deserialize_json(data: dict) -> GetApplianceSizingRecommendationOutput:
    out: GetApplianceSizingRecommendationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Projections") is not None:
        import capo_backup_external.types.sizing_projection_list

        out["projections"] = (
            capo_backup_external.types.sizing_projection_list.deserialize_json(
                data["Projections"]
            )
        )
    else:
        out["projections"] = []
    return out
