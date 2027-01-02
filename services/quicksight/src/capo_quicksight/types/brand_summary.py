"""Generated from Smithy shape ``com.amazonaws.quicksight#BrandSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.arn
    import capo_quicksight.types.brand_status
    import capo_quicksight.types.description
    import capo_quicksight.types.name
    import capo_quicksight.types.short_restrictive_resource_id


class BrandSummary(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the brand.</p>"""
    brand_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID of the Quick brand.</p>"""
    brand_name: NotRequired["capo_quicksight.types.name.Name"]
    """<p>The name of the brand.</p>"""
    description: NotRequired["capo_quicksight.types.description.Description"]
    """<p>The description of the brand.</p>"""
    brand_status: NotRequired["capo_quicksight.types.brand_status.BrandStatus"]
    """<p>The status of the brand.</p>"""
    created_time: NotRequired["datetime.datetime"]
    """<p>The time that the brand was created.</p>"""
    last_updated_time: NotRequired["datetime.datetime"]
    """<p>The time when the brand was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BrandSummary:
    out: BrandSummary = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("BrandId") is not None:
        out["brand_id"] = data["BrandId"]
    if data.get("BrandName") is not None:
        out["brand_name"] = data["BrandName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("BrandStatus") is not None:
        import capo_quicksight.types.brand_status

        out["brand_status"] = capo_quicksight.types.brand_status._deserialize_json(
            data["BrandStatus"]
        )
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["created_time"] = (
            capo_quicksight.types._prelude.timestamp._deserialize_json(
                data["CreatedTime"]
            )
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["last_updated_time"] = (
            capo_quicksight.types._prelude.timestamp._deserialize_json(
                data["LastUpdatedTime"]
            )
        )
    return out
