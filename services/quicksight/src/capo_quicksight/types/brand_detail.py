"""Generated from Smithy shape ``com.amazonaws.quicksight#BrandDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.arn
    import capo_quicksight.types.brand_status
    import capo_quicksight.types.brand_version_status
    import capo_quicksight.types.error_list
    import capo_quicksight.types.logo
    import capo_quicksight.types.short_restrictive_resource_id


class BrandDetail(TypedDict, closed=True):
    brand_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the Quick brand.</p>"""
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the brand.</p>"""
    brand_status: NotRequired["capo_quicksight.types.brand_status.BrandStatus"]
    """<p>The status of the brand.</p>"""
    created_time: NotRequired["datetime.datetime"]
    """<p>The time that the brand was created.</p>"""
    last_updated_time: NotRequired["datetime.datetime"]
    """<p>The last time the brand was updated.</p>"""
    version_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID of the version.</p>"""
    version_status: NotRequired[
        "capo_quicksight.types.brand_version_status.BrandVersionStatus"
    ]
    """<p>The status of the version.</p>"""
    errors: NotRequired["capo_quicksight.types.error_list.ErrorList"]
    """<p>A list of errors that occurred during the most recent brand operation.</p>"""
    logo: NotRequired["capo_quicksight.types.logo.Logo"]
    """<p>The logo details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BrandDetail:
    out: BrandDetail = {}  # type: ignore[typeddict-item]
    if data.get("BrandId") is not None:
        out["brand_id"] = data["BrandId"]
    else:
        out["brand_id"] = ""
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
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
    if data.get("VersionId") is not None:
        out["version_id"] = data["VersionId"]
    if data.get("VersionStatus") is not None:
        import capo_quicksight.types.brand_version_status

        out["version_status"] = (
            capo_quicksight.types.brand_version_status._deserialize_json(
                data["VersionStatus"]
            )
        )
    if data.get("Errors") is not None:
        import capo_quicksight.types.error_list

        out["errors"] = capo_quicksight.types.error_list._deserialize_json(
            data["Errors"]
        )
    if data.get("Logo") is not None:
        import capo_quicksight.types.logo

        out["logo"] = capo_quicksight.types.logo._deserialize_json(data["Logo"])
    return out
