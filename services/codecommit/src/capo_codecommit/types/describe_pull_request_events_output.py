"""Generated from Smithy shape ``com.amazonaws.codecommit#DescribePullRequestEventsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.next_token
    import capo_codecommit.types.pull_request_event_list


class DescribePullRequestEventsOutput(TypedDict, closed=True):
    pull_request_events: (
        "capo_codecommit.types.pull_request_event_list.PullRequestEventList"
    )
    """<p>Information about the pull request events.</p>"""
    next_token: NotRequired["capo_codecommit.types.next_token.NextToken"]
    """<p>An enumeration token that can be used in a request to return the next batch of the results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribePullRequestEventsOutput:
    out: DescribePullRequestEventsOutput = {}  # type: ignore[typeddict-item]
    if data.get("pullRequestEvents") is not None:
        import capo_codecommit.types.pull_request_event_list

        out["pull_request_events"] = (
            capo_codecommit.types.pull_request_event_list._deserialize_aws_json_1_1(
                data["pullRequestEvents"]
            )
        )
    else:
        out["pull_request_events"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
