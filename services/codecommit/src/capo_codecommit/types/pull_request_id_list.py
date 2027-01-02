"""Generated from Smithy shape ``com.amazonaws.codecommit#PullRequestIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.pull_request_id

PullRequestIdList: TypeAlias = list[
    "capo_codecommit.types.pull_request_id.PullRequestId"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PullRequestIdList:
    return [item for item in data if item is not None]
