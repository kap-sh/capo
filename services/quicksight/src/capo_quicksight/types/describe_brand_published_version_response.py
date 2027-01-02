"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeBrandPublishedVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.brand_definition
    import capo_quicksight.types.brand_detail
    import capo_quicksight.types.string


class DescribeBrandPublishedVersionResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    brand_detail: NotRequired["capo_quicksight.types.brand_detail.BrandDetail"]
    """<p>The details of the brand.</p>"""
    brand_definition: NotRequired[
        "capo_quicksight.types.brand_definition.BrandDefinition"
    ]
    """<p>The definition of the brand.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeBrandPublishedVersionResponse:
    out: DescribeBrandPublishedVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("BrandDetail") is not None:
        import capo_quicksight.types.brand_detail

        out["brand_detail"] = capo_quicksight.types.brand_detail._deserialize_json(
            data["BrandDetail"]
        )
    if data.get("BrandDefinition") is not None:
        import capo_quicksight.types.brand_definition

        out["brand_definition"] = (
            capo_quicksight.types.brand_definition._deserialize_json(
                data["BrandDefinition"]
            )
        )
    return out
