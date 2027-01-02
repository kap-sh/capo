"""Generated from Smithy shape ``com.amazonaws.codecommit#MergePullRequestByFastForwardOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.pull_request


class MergePullRequestByFastForwardOutput(TypedDict, closed=True):
    pull_request: NotRequired["capo_codecommit.types.pull_request.PullRequest"]
    """<p>Information about the specified pull request, including the merge.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MergePullRequestByFastForwardOutput:
    out: MergePullRequestByFastForwardOutput = {}  # type: ignore[typeddict-item]
    if data.get("pullRequest") is not None:
        import capo_codecommit.types.pull_request

        out["pull_request"] = (
            capo_codecommit.types.pull_request._deserialize_aws_json_1_1(
                data["pullRequest"]
            )
        )
    return out
