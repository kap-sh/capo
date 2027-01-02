"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeAccountCustomPermissionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id


class DescribeAccountCustomPermissionRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account for which you want to describe the applied custom permissions profile.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeAccountCustomPermissionRequest) -> dict:
    out: dict = {}
    return out
