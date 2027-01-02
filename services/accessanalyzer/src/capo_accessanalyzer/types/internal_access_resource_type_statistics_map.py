"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#InternalAccessResourceTypeStatisticsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.internal_access_resource_type_details
    import capo_accessanalyzer.types.resource_type

InternalAccessResourceTypeStatisticsMap: TypeAlias = dict[
    "capo_accessanalyzer.types.resource_type.ResourceType",
    "capo_accessanalyzer.types.internal_access_resource_type_details.InternalAccessResourceTypeDetails",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InternalAccessResourceTypeStatisticsMap:
    out: InternalAccessResourceTypeStatisticsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_accessanalyzer.types.internal_access_resource_type_details

        out[key] = (
            capo_accessanalyzer.types.internal_access_resource_type_details._deserialize_json(
                value
            )
        )
    return out
