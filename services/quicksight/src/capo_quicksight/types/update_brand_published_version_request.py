"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateBrandPublishedVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.short_restrictive_resource_id


class UpdateBrandPublishedVersionRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that owns the brand.</p>"""
    brand_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the Quick brand.</p>"""
    version_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the published version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateBrandPublishedVersionRequest) -> dict:
    out: dict = {}
    out["VersionId"] = value["version_id"]
    return out
