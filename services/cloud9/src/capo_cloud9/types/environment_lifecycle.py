"""Generated from Smithy shape ``com.amazonaws.cloud9#EnvironmentLifecycle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloud9.types.environment_lifecycle_status
    import capo_cloud9.types.string


class EnvironmentLifecycle(TypedDict, closed=True):
    status: NotRequired[
        "capo_cloud9.types.environment_lifecycle_status.EnvironmentLifecycleStatus"
    ]
    """<p>The current creation or deletion lifecycle state of the environment.</p> <ul> <li> <p> <code>CREATING</code>: The environment is in the process of being created.</p> </li> <li> <p> <code>CREATED</code>: The environment was successfully created.</p> </li> <li> <p> <code>CREATE_FAILED</code>: The environment failed to be created.</p> </li> <li> <p> <code>DELETING</code>: The environment is in the process of being deleted.</p> </li> <li> <p> <code>DELETE_FAILED</code>: The environment failed to delete.</p> </li> </ul>"""
    reason: NotRequired["capo_cloud9.types.string.String"]
    """<p>Any informational message about the lifecycle state of the environment.</p>"""
    failure_resource: NotRequired["capo_cloud9.types.string.String"]
    """<p>If the environment failed to delete, the Amazon Resource Name (ARN) of the related Amazon Web Services resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EnvironmentLifecycle:
    out: EnvironmentLifecycle = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_cloud9.types.environment_lifecycle_status

        out["status"] = (
            capo_cloud9.types.environment_lifecycle_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    if data.get("failureResource") is not None:
        out["failure_resource"] = data["failureResource"]
    return out
