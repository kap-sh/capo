"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#ResourceTypeStatisticsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.resource_type
    import capo_accessanalyzer.types.resource_type_details

ResourceTypeStatisticsMap: TypeAlias = dict[
    "capo_accessanalyzer.types.resource_type.ResourceType",
    "capo_accessanalyzer.types.resource_type_details.ResourceTypeDetails",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceTypeStatisticsMap:
    out: ResourceTypeStatisticsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_accessanalyzer.types.resource_type_details

        out[key] = capo_accessanalyzer.types.resource_type_details._deserialize_json(
            value
        )
    return out
