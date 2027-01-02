"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeFolderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.restrictive_resource_id


class DescribeFolderRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID for the Amazon Web Services account that contains the folder.</p>"""
    folder_id: "capo_quicksight.types.restrictive_resource_id.RestrictiveResourceId"
    """<p>The ID of the folder.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeFolderRequest) -> dict:
    out: dict = {}
    return out
