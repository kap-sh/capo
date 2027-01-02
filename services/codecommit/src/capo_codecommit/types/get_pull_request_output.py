"""Generated from Smithy shape ``com.amazonaws.codecommit#GetPullRequestOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_codecommit.errors import DeserializationError

if TYPE_CHECKING:
    import capo_codecommit.types.pull_request


class GetPullRequestOutput(TypedDict, closed=True):
    pull_request: "capo_codecommit.types.pull_request.PullRequest"
    """<p>Information about the specified pull request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetPullRequestOutput:
    out: GetPullRequestOutput = {}  # type: ignore[typeddict-item]
    if data.get("pullRequest") is not None:
        import capo_codecommit.types.pull_request

        out["pull_request"] = (
            capo_codecommit.types.pull_request._deserialize_aws_json_1_1(
                data["pullRequest"]
            )
        )
    else:
        raise DeserializationError("GetPullRequestOutput.pull_request required")
    return out
