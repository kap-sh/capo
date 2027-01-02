"""Generated from Smithy shape ``com.amazonaws.codecommit#PullRequestEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.pull_request_event

PullRequestEventList: TypeAlias = list[
    "capo_codecommit.types.pull_request_event.PullRequestEvent"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PullRequestEventList:
    import capo_codecommit.types.pull_request_event

    out: PullRequestEventList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecommit.types.pull_request_event._deserialize_aws_json_1_1(item)
        )
    return out
