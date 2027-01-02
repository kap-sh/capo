"""Generated from Smithy shape ``com.amazonaws.cloudcontrol#HookProgressEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudcontrol.types.hook_failure_mode
    import capo_cloudcontrol.types.hook_invocation_point
    import capo_cloudcontrol.types.hook_status
    import capo_cloudcontrol.types.hook_type_arn
    import capo_cloudcontrol.types.status_message
    import capo_cloudcontrol.types.timestamp
    import capo_cloudcontrol.types.type_name
    import capo_cloudcontrol.types.type_version_id


class HookProgressEvent(TypedDict, closed=True):
    hook_type_name: NotRequired["capo_cloudcontrol.types.type_name.TypeName"]
    """<p>The type name of the Hook being invoked.</p>"""
    hook_type_version_id: NotRequired[
        "capo_cloudcontrol.types.type_version_id.TypeVersionId"
    ]
    """<p>The type version of the Hook being invoked.</p>"""
    hook_type_arn: NotRequired["capo_cloudcontrol.types.hook_type_arn.HookTypeArn"]
    """<p>The ARN of the Hook being invoked.</p>"""
    invocation_point: NotRequired[
        "capo_cloudcontrol.types.hook_invocation_point.HookInvocationPoint"
    ]
    """<p>States whether the Hook is invoked before or after resource provisioning.</p>"""
    hook_status: NotRequired["capo_cloudcontrol.types.hook_status.HookStatus"]
    """<p>The status of the Hook invocation. The following are potential statuses:</p> <ul> <li> <p> <code>HOOK_PENDING</code>: The Hook was added to the invocation plan, but not yet invoked.</p> </li> <li> <p> <code>HOOK_IN_PROGRESS</code>: The Hook was invoked, but hasn't completed.</p> </li> <li> <p> <code>HOOK_COMPLETE_SUCCEEDED</code>: The Hook invocation is complete with a successful result.</p> </li> <li> <p> <code>HOOK_COMPLETE_FAILED</code>: The Hook invocation is complete with a failed result.</p> </li> <li> <p> <code>HOOK_FAILED</code>: The Hook invocation didn't complete successfully.</p> </li> </ul>"""
    hook_event_time: NotRequired["capo_cloudcontrol.types.timestamp.Timestamp"]
    """<p>The time that the Hook invocation request initiated.</p>"""
    hook_status_message: NotRequired[
        "capo_cloudcontrol.types.status_message.StatusMessage"
    ]
    """<p>The message explaining the current Hook status.</p>"""
    failure_mode: NotRequired[
        "capo_cloudcontrol.types.hook_failure_mode.HookFailureMode"
    ]
    """<p>The failure mode of the invocation. The following are the potential statuses:</p> <ul> <li> <p> <code>FAIL</code>: This will fail the Hook invocation and the request associated with it.</p> </li> <li> <p> <code>WARN</code>: This will fail the Hook invocation, but not the request associated with it.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> HookProgressEvent:
    out: HookProgressEvent = {}  # type: ignore[typeddict-item]
    if data.get("HookTypeName") is not None:
        out["hook_type_name"] = data["HookTypeName"]
    if data.get("HookTypeVersionId") is not None:
        out["hook_type_version_id"] = data["HookTypeVersionId"]
    if data.get("HookTypeArn") is not None:
        out["hook_type_arn"] = data["HookTypeArn"]
    if data.get("InvocationPoint") is not None:
        out["invocation_point"] = data["InvocationPoint"]
    if data.get("HookStatus") is not None:
        out["hook_status"] = data["HookStatus"]
    if data.get("HookEventTime") is not None:
        import capo_cloudcontrol.types.timestamp

        out["hook_event_time"] = (
            capo_cloudcontrol.types.timestamp._deserialize_aws_json_1_0(
                data["HookEventTime"]
            )
        )
    if data.get("HookStatusMessage") is not None:
        out["hook_status_message"] = data["HookStatusMessage"]
    if data.get("FailureMode") is not None:
        out["failure_mode"] = data["FailureMode"]
    return out
