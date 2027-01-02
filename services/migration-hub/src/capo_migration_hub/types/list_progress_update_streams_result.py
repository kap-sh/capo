"""Generated from Smithy shape ``com.amazonaws.migrationhub#ListProgressUpdateStreamsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migration_hub.types.progress_update_stream_summary_list
    import capo_migration_hub.types.token


class ListProgressUpdateStreamsResult(TypedDict, closed=True):
    progress_update_stream_summary_list: NotRequired[
        "capo_migration_hub.types.progress_update_stream_summary_list.ProgressUpdateStreamSummaryList"
    ]
    """<p>List of progress update streams up to the max number of results passed in the input.</p>"""
    next_token: NotRequired["capo_migration_hub.types.token.Token"]
    """<p>If there are more streams created than the max result, return the next token to be passed to the next call as a bookmark of where to start from.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListProgressUpdateStreamsResult:
    out: ListProgressUpdateStreamsResult = {}  # type: ignore[typeddict-item]
    if data.get("ProgressUpdateStreamSummaryList") is not None:
        import capo_migration_hub.types.progress_update_stream_summary_list

        out["progress_update_stream_summary_list"] = (
            capo_migration_hub.types.progress_update_stream_summary_list._deserialize_aws_json_1_1(
                data["ProgressUpdateStreamSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
