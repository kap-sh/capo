"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ListArchivesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.archive_response_list
    import capo_cloudwatch_events.types.next_token


class ListArchivesResponse(TypedDict, closed=True):
    archives: NotRequired[
        "capo_cloudwatch_events.types.archive_response_list.ArchiveResponseList"
    ]
    """<p>An array of <code>Archive</code> objects that include details about an archive.</p>"""
    next_token: NotRequired["capo_cloudwatch_events.types.next_token.NextToken"]
    """<p>The token returned by a previous call to retrieve the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListArchivesResponse:
    out: ListArchivesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Archives") is not None:
        import capo_cloudwatch_events.types.archive_response_list

        out["archives"] = (
            capo_cloudwatch_events.types.archive_response_list._deserialize_aws_json_1_1(
                data["Archives"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
