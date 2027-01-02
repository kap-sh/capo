"""Generated from Smithy shape ``com.amazonaws.kendra#ClickFeedback``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.result_id
    import capo_kendra.types.timestamp


class ClickFeedback(TypedDict, closed=True):
    result_id: "capo_kendra.types.result_id.ResultId"
    """<p>The identifier of the search result that was clicked.</p>"""
    click_time: "capo_kendra.types.timestamp.Timestamp"
    """<p>The Unix timestamp when the result was clicked.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClickFeedback) -> dict:
    out: dict = {}
    out["ResultId"] = value["result_id"]
    import capo_kendra.types.timestamp

    out["ClickTime"] = capo_kendra.types.timestamp._serialize_aws_json_1_1(
        value["click_time"]
    )
    return out
