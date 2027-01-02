"""Generated from Smithy shape ``com.amazonaws.codecommit#RepositoryTriggerExecutionFailure``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.repository_trigger_execution_failure_message
    import capo_codecommit.types.repository_trigger_name


class RepositoryTriggerExecutionFailure(TypedDict, closed=True):
    trigger: NotRequired[
        "capo_codecommit.types.repository_trigger_name.RepositoryTriggerName"
    ]
    """<p>The name of the trigger that did not run.</p>"""
    failure_message: NotRequired[
        "capo_codecommit.types.repository_trigger_execution_failure_message.RepositoryTriggerExecutionFailureMessage"
    ]
    """<p>Message information about the trigger that did not run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RepositoryTriggerExecutionFailure:
    out: RepositoryTriggerExecutionFailure = {}  # type: ignore[typeddict-item]
    if data.get("trigger") is not None:
        out["trigger"] = data["trigger"]
    if data.get("failureMessage") is not None:
        out["failure_message"] = data["failureMessage"]
    return out
