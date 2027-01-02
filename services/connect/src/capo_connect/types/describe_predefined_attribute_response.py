"""Generated from Smithy shape ``com.amazonaws.connect#DescribePredefinedAttributeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.predefined_attribute


class DescribePredefinedAttributeResponse(TypedDict, closed=True):
    predefined_attribute: NotRequired[
        "capo_connect.types.predefined_attribute.PredefinedAttribute"
    ]
    """<p>Information about the predefined attribute.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribePredefinedAttributeResponse:
    out: DescribePredefinedAttributeResponse = {}  # type: ignore[typeddict-item]
    if data.get("PredefinedAttribute") is not None:
        import capo_connect.types.predefined_attribute

        out["predefined_attribute"] = (
            capo_connect.types.predefined_attribute._deserialize_json(
                data["PredefinedAttribute"]
            )
        )
    return out
