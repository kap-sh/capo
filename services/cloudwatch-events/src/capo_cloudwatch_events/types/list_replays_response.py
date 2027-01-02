"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ListReplaysResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.next_token
    import capo_cloudwatch_events.types.replay_list


class ListReplaysResponse(TypedDict, closed=True):
    replays: NotRequired["capo_cloudwatch_events.types.replay_list.ReplayList"]
    """<p>An array of <code>Replay</code> objects that contain information about the replay.</p>"""
    next_token: NotRequired["capo_cloudwatch_events.types.next_token.NextToken"]
    """<p>The token returned by a previous call to retrieve the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListReplaysResponse:
    out: ListReplaysResponse = {}  # type: ignore[typeddict-item]
    if data.get("Replays") is not None:
        import capo_cloudwatch_events.types.replay_list

        out["replays"] = (
            capo_cloudwatch_events.types.replay_list._deserialize_aws_json_1_1(
                data["Replays"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
