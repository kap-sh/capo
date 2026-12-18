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
def serialize_json(value: DescribeRefreshScheduleRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeRefreshScheduleRequest:
    out: DescribeRefreshScheduleRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("DataSetId") is not None:
        out["data_set_id"] = data["DataSetId"]
    else:
        out["data_set_id"] = ""
    if data.get("ScheduleId") is not None:
        out["schedule_id"] = data["ScheduleId"]
    else:
        out["schedule_id"] = ""
    return out
