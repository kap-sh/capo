"""Generated from Smithy shape ``com.amazonaws.codecommit#PullRequestStatusChangedEventMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.pull_request_status_enum


class PullRequestStatusChangedEventMetadata(TypedDict, closed=True):
    pull_request_status: NotRequired[
        "capo_codecommit.types.pull_request_status_enum.PullRequestStatusEnum"
    ]
    """<p>The changed status of the pull request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PullRequestStatusChangedEventMetadata:
    out: PullRequestStatusChangedEventMetadata = {}  # type: ignore[typeddict-item]
    if data.get("pullRequestStatus") is not None:
        import capo_codecommit.types.pull_request_status_enum

        out["pull_request_status"] = (
            capo_codecommit.types.pull_request_status_enum._deserialize_aws_json_1_1(
                data["pullRequestStatus"]
            )
        )
    return out
