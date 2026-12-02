"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AcceptForkPullRequestDeploymentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.fork_pull_request_acceptance_outcome


class AcceptForkPullRequestDeploymentResponse(TypedDict, closed=True):
    outcome: "capo_amplifygen3.types.fork_pull_request_acceptance_outcome.ForkPullRequestAcceptanceOutcome"
    """<p>The outcome of the request. Indicates whether the commit was newly accepted or had already been accepted.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AcceptForkPullRequestDeploymentResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.fork_pull_request_acceptance_outcome

    out["Outcome"] = (
        capo_amplifygen3.types.fork_pull_request_acceptance_outcome.serialize_json(
            value["outcome"]
        )
    )
    return out


def deserialize_json(data: dict) -> AcceptForkPullRequestDeploymentResponse:
    out: AcceptForkPullRequestDeploymentResponse = {}  # type: ignore[typeddict-item]
    if data.get("Outcome") is not None:
        import capo_amplifygen3.types.fork_pull_request_acceptance_outcome

        out["outcome"] = (
            capo_amplifygen3.types.fork_pull_request_acceptance_outcome.deserialize_json(
                data["Outcome"]
            )
        )
    else:
        import typing

        out["outcome"] = typing.cast(
            "capo_amplifygen3.types.fork_pull_request_acceptance_outcome.ForkPullRequestAcceptanceOutcome",
            "",
        )
    return out
