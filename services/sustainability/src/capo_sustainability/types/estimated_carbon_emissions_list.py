"""Generated from Smithy shape ``com.amazonaws.sustainability#EstimatedCarbonEmissionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sustainability.types.estimated_carbon_emissions

EstimatedCarbonEmissionsList: TypeAlias = list[
    "capo_sustainability.types.estimated_carbon_emissions.EstimatedCarbonEmissions"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EstimatedCarbonEmissionsList:
    import capo_sustainability.types.estimated_carbon_emissions

    out: EstimatedCarbonEmissionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sustainability.types.estimated_carbon_emissions._deserialize_json(item)
        )
    return out
