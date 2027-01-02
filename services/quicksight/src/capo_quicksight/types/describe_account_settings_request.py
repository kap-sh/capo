"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeAccountSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id


class DescribeAccountSettingsRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID for the Amazon Web Services account that contains the settings that you want to list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeAccountSettingsRequest) -> dict:
    out: dict = {}
    return out
