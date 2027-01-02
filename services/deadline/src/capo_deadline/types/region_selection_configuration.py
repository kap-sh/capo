"""Generated from Smithy shape ``com.amazonaws.deadline#RegionSelectionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.additional_fleet_regions


class RegionSelectionConfiguration(TypedDict, closed=True):
    regions: "capo_deadline.types.additional_fleet_regions.AdditionalFleetRegions"
    """The list of additional Amazon Web Services Regions in which the fleet can launch workers. Each entry identifies one Region. To make the fleet single-Region, omit <code>multiRegionConfiguration</code>."""


# --- restJson1 ser/de ---
def _serialize_json(value: RegionSelectionConfiguration) -> dict:
    out: dict = {}
    import capo_deadline.types.additional_fleet_regions

    out["regions"] = capo_deadline.types.additional_fleet_regions._serialize_json(
        value["regions"]
    )
    return out


def _deserialize_json(data: dict) -> RegionSelectionConfiguration:
    out: RegionSelectionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("regions") is not None:
        import capo_deadline.types.additional_fleet_regions

        out["regions"] = capo_deadline.types.additional_fleet_regions._deserialize_json(
            data["regions"]
        )
    else:
        out["regions"] = []
    return out
