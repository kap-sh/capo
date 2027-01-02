"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeRefreshScheduleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.resource_id
    import capo_quicksight.types.string


class DescribeRefreshScheduleRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The Amazon Web Services account ID.</p>"""
    data_set_id: "capo_quicksight.types.resource_id.ResourceId"
    """<p>The ID of the dataset.</p>"""
    schedule_id: "capo_quicksight.types.string.String"
    """<p>The ID of the refresh schedule.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeRefreshScheduleRequest) -> dict:
    out: dict = {}
    return out
