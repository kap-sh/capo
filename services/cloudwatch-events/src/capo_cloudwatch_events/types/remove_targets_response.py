"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#RemoveTargetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.integer
    import capo_cloudwatch_events.types.remove_targets_result_entry_list


class RemoveTargetsResponse(TypedDict, closed=True):
    failed_entry_count: "capo_cloudwatch_events.types.integer.Integer"
    """<p>The number of failed entries.</p>"""
    failed_entries: NotRequired[
        "capo_cloudwatch_events.types.remove_targets_result_entry_list.RemoveTargetsResultEntryList"
    ]
    """<p>The failed target entries.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RemoveTargetsResponse:
    out: RemoveTargetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("FailedEntryCount") is not None:
        out["failed_entry_count"] = data["FailedEntryCount"]
    else:
        out["failed_entry_count"] = 0
    if data.get("FailedEntries") is not None:
        import capo_cloudwatch_events.types.remove_targets_result_entry_list

        out["failed_entries"] = (
            capo_cloudwatch_events.types.remove_targets_result_entry_list._deserialize_aws_json_1_1(
                data["FailedEntries"]
            )
        )
    return out
