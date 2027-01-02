"""Generated from Smithy shape ``com.amazonaws.customerprofiles#RecommendationMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.metadata_columns_list


class RecommendationMetadata(TypedDict, closed=True):
    columns: NotRequired[
        "capo_customer_profiles.types.metadata_columns_list.MetadataColumnsList"
    ]
    """<p>A list of metadata column names from your Items dataset to include in the recommendation response.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RecommendationMetadata) -> dict:
    out: dict = {}
    if "columns" in value:
        import capo_customer_profiles.types.metadata_columns_list

        out["Columns"] = (
            capo_customer_profiles.types.metadata_columns_list._serialize_json(
                value["columns"]
            )
        )
    return out
