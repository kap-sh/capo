"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentGitSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.branch_match_patterns
    import capo_amplifygen3.types.deployment_trigger_events


class EnvironmentGitSourceRequest(TypedDict, closed=True):
    branch_match_patterns: (
        "capo_amplifygen3.types.branch_match_patterns.BranchMatchPatterns"
    )
    """<p>The branch name patterns that trigger a deployment.</p>"""
    deployment_trigger_events: NotRequired[
        "capo_amplifygen3.types.deployment_trigger_events.DeploymentTriggerEvents"
    ]
    """<p>The Git events that trigger a deployment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: EnvironmentGitSourceRequest) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.branch_match_patterns

    out["BranchMatchPatterns"] = (
        capo_amplifygen3.types.branch_match_patterns.serialize_json(
            value["branch_match_patterns"]
        )
    )
    if "deployment_trigger_events" in value:
        import capo_amplifygen3.types.deployment_trigger_events

        out["DeploymentTriggerEvents"] = (
            capo_amplifygen3.types.deployment_trigger_events.serialize_json(
                value["deployment_trigger_events"]
            )
        )
    return out


def deserialize_json(data: dict) -> EnvironmentGitSourceRequest:
    out: EnvironmentGitSourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("BranchMatchPatterns") is not None:
        import capo_amplifygen3.types.branch_match_patterns

        out["branch_match_patterns"] = (
            capo_amplifygen3.types.branch_match_patterns.deserialize_json(
                data["BranchMatchPatterns"]
            )
        )
    else:
        out["branch_match_patterns"] = []
    if data.get("DeploymentTriggerEvents") is not None:
        import capo_amplifygen3.types.deployment_trigger_events

        out["deployment_trigger_events"] = (
            capo_amplifygen3.types.deployment_trigger_events.deserialize_json(
                data["DeploymentTriggerEvents"]
            )
        )
    return out
