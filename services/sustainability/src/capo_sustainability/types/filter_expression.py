"""Generated from Smithy shape ``com.amazonaws.sustainability#FilterExpression``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sustainability.types.dimension_list_map


class FilterExpression(TypedDict, closed=True):
    dimensions: NotRequired[
        "capo_sustainability.types.dimension_list_map.DimensionListMap"
    ]
    """<p>Filters environmental impact values by specific dimension values.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FilterExpression) -> dict:
    out: dict = {}
    if "dimensions" in value:
        import capo_sustainability.types.dimension_list_map

        out["Dimensions"] = (
            capo_sustainability.types.dimension_list_map._serialize_json(
                value["dimensions"]
            )
        )
    return out
