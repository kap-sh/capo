"""Generated from Smithy shape ``com.amazonaws.cloudformation#GetHookResultOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.annotation_list
    import capo_cloudformation.types.hook_failure_mode
    import capo_cloudformation.types.hook_invocation_id
    import capo_cloudformation.types.hook_invocation_point
    import capo_cloudformation.types.hook_status
    import capo_cloudformation.types.hook_status_reason
    import capo_cloudformation.types.hook_target
    import capo_cloudformation.types.hook_type_arn
    import capo_cloudformation.types.hook_type_configuration_version_id
    import capo_cloudformation.types.hook_type_name
    import capo_cloudformation.types.hook_type_version_id
    import capo_cloudformation.types.timestamp


class GetHookResultOutput(TypedDict, closed=True):
    hook_result_id: NotRequired[
        "capo_cloudformation.types.hook_invocation_id.HookInvocationId"
    ]
    """<p>The unique identifier of the Hook result.</p>"""
    invocation_point: NotRequired[
        "capo_cloudformation.types.hook_invocation_point.HookInvocationPoint"
    ]
    """<p>The specific point in the provisioning process where the Hook is invoked.</p>"""
    failure_mode: NotRequired[
        "capo_cloudformation.types.hook_failure_mode.HookFailureMode"
    ]
    """<p>The failure mode of the invocation.</p>"""
    type_name: NotRequired["capo_cloudformation.types.hook_type_name.HookTypeName"]
    """<p>The name of the Hook that was invoked.</p>"""
    original_type_name: NotRequired[
        "capo_cloudformation.types.hook_type_name.HookTypeName"
    ]
    """<p>The original public type name of the Hook when an alias is used.</p> <p>For example, if you activate <code>AWS::Hooks::GuardHook</code> with alias <code>MyCompany::Custom::GuardHook</code>, then <code>TypeName</code> will be <code>MyCompany::Custom::GuardHook</code> and <code>OriginalTypeName</code> will be <code>AWS::Hooks::GuardHook</code>. </p>"""
    type_version_id: NotRequired[
        "capo_cloudformation.types.hook_type_version_id.HookTypeVersionId"
    ]
    """<p>The version identifier of the Hook that was invoked.</p>"""
    type_configuration_version_id: NotRequired[
        "capo_cloudformation.types.hook_type_configuration_version_id.HookTypeConfigurationVersionId"
    ]
    """<p>The version identifier of the Hook configuration data that was used during invocation.</p>"""
    type_arn: NotRequired["capo_cloudformation.types.hook_type_arn.HookTypeArn"]
    """<p>The Amazon Resource Name (ARN) of the Hook.</p>"""
    status: NotRequired["capo_cloudformation.types.hook_status.HookStatus"]
    """<p>The status of the Hook invocation. The following statuses are possible:</p> <ul> <li> <p> <code>HOOK_IN_PROGRESS</code>: The Hook is currently running.</p> </li> <li> <p> <code>HOOK_COMPLETE_SUCCEEDED</code>: The Hook completed successfully.</p> </li> <li> <p> <code>HOOK_COMPLETE_FAILED</code>: The Hook completed but failed validation.</p> </li> <li> <p> <code>HOOK_FAILED</code>: The Hook encountered an error during execution.</p> </li> </ul>"""
    hook_status_reason: NotRequired[
        "capo_cloudformation.types.hook_status_reason.HookStatusReason"
    ]
    """<p>A message that provides additional details about the Hook invocation status.</p>"""
    invoked_at: NotRequired["capo_cloudformation.types.timestamp.Timestamp"]
    """<p>The timestamp when the Hook was invoked.</p>"""
    target: NotRequired["capo_cloudformation.types.hook_target.HookTarget"]
    """<p>Information about the target of the Hook invocation.</p>"""
    annotations: NotRequired["capo_cloudformation.types.annotation_list.AnnotationList"]
    """<p>A list of objects with additional information and guidance that can help you resolve a failed Hook invocation.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GetHookResultOutput:
    out: GetHookResultOutput = {}  # type: ignore[typeddict-item]
    child_hook_result_id = el.find("HookResultId")
    if child_hook_result_id is not None:
        out["hook_result_id"] = str(child_hook_result_id.text or "")
    child_invocation_point = el.find("InvocationPoint")
    if child_invocation_point is not None:
        import capo_cloudformation.types.hook_invocation_point

        out["invocation_point"] = (
            capo_cloudformation.types.hook_invocation_point._deserialize_query(
                child_invocation_point
            )
        )
    child_failure_mode = el.find("FailureMode")
    if child_failure_mode is not None:
        import capo_cloudformation.types.hook_failure_mode

        out["failure_mode"] = (
            capo_cloudformation.types.hook_failure_mode._deserialize_query(
                child_failure_mode
            )
        )
    child_type_name = el.find("TypeName")
    if child_type_name is not None:
        out["type_name"] = str(child_type_name.text or "")
    child_original_type_name = el.find("OriginalTypeName")
    if child_original_type_name is not None:
        out["original_type_name"] = str(child_original_type_name.text or "")
    child_type_version_id = el.find("TypeVersionId")
    if child_type_version_id is not None:
        out["type_version_id"] = str(child_type_version_id.text or "")
    child_type_configuration_version_id = el.find("TypeConfigurationVersionId")
    if child_type_configuration_version_id is not None:
        out["type_configuration_version_id"] = str(
            child_type_configuration_version_id.text or ""
        )
    child_type_arn = el.find("TypeArn")
    if child_type_arn is not None:
        out["type_arn"] = str(child_type_arn.text or "")
    child_status = el.find("Status")
    if child_status is not None:
        import capo_cloudformation.types.hook_status

        out["status"] = capo_cloudformation.types.hook_status._deserialize_query(
            child_status
        )
    child_hook_status_reason = el.find("HookStatusReason")
    if child_hook_status_reason is not None:
        out["hook_status_reason"] = str(child_hook_status_reason.text or "")
    child_invoked_at = el.find("InvokedAt")
    if child_invoked_at is not None:
        import capo_cloudformation.types.timestamp

        out["invoked_at"] = capo_cloudformation.types.timestamp._deserialize_query(
            child_invoked_at
        )
    child_target = el.find("Target")
    if child_target is not None:
        import capo_cloudformation.types.hook_target

        out["target"] = capo_cloudformation.types.hook_target._deserialize_query(
            child_target
        )
    child_annotations = el.find("Annotations")
    if child_annotations is not None:
        import capo_cloudformation.types.annotation_list

        out["annotations"] = (
            capo_cloudformation.types.annotation_list._deserialize_query(
                child_annotations
            )
        )
    return out
