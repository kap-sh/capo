"""Generated from Smithy shape ``com.amazonaws.cloudformation#OperationEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.beacon_stack_operation_status
    import capo_cloudformation.types.client_request_token
    import capo_cloudformation.types.detailed_status
    import capo_cloudformation.types.event_id
    import capo_cloudformation.types.event_type
    import capo_cloudformation.types.hook_failure_mode
    import capo_cloudformation.types.hook_invocation_point
    import capo_cloudformation.types.hook_status
    import capo_cloudformation.types.hook_status_reason
    import capo_cloudformation.types.hook_type
    import capo_cloudformation.types.logical_resource_id
    import capo_cloudformation.types.operation_id
    import capo_cloudformation.types.operation_type
    import capo_cloudformation.types.physical_resource_id
    import capo_cloudformation.types.resource_properties
    import capo_cloudformation.types.resource_status
    import capo_cloudformation.types.resource_status_reason
    import capo_cloudformation.types.resource_type
    import capo_cloudformation.types.stack_id
    import capo_cloudformation.types.timestamp
    import capo_cloudformation.types.validation_name
    import capo_cloudformation.types.validation_path
    import capo_cloudformation.types.validation_status
    import capo_cloudformation.types.validation_status_reason


class OperationEvent(TypedDict, closed=True):
    event_id: NotRequired["capo_cloudformation.types.event_id.EventId"]
    """<p>A unique identifier for this event.</p>"""
    stack_id: NotRequired["capo_cloudformation.types.stack_id.StackId"]
    """<p>The unique ID name of the instance of the stack.</p>"""
    operation_id: NotRequired["capo_cloudformation.types.operation_id.OperationId"]
    """<p>The unique identifier of the operation this event belongs to.</p>"""
    operation_type: NotRequired[
        "capo_cloudformation.types.operation_type.OperationType"
    ]
    """<p>The type of operation.</p>"""
    operation_status: NotRequired[
        "capo_cloudformation.types.beacon_stack_operation_status.BeaconStackOperationStatus"
    ]
    """<p>The current status of the operation.</p>"""
    event_type: NotRequired["capo_cloudformation.types.event_type.EventType"]
    """<p>The type of event.</p>"""
    logical_resource_id: NotRequired[
        "capo_cloudformation.types.logical_resource_id.LogicalResourceId"
    ]
    """<p>The logical name of the resource as specified in the template.</p>"""
    physical_resource_id: NotRequired[
        "capo_cloudformation.types.physical_resource_id.PhysicalResourceId"
    ]
    """<p>The name or unique identifier that corresponds to a physical instance ID of a resource.</p>"""
    resource_type: NotRequired["capo_cloudformation.types.resource_type.ResourceType"]
    """<p>Type of resource.</p>"""
    timestamp: NotRequired["capo_cloudformation.types.timestamp.Timestamp"]
    """<p>Time the status was updated.</p>"""
    start_time: NotRequired["capo_cloudformation.types.timestamp.Timestamp"]
    """<p>The time when the event started.</p>"""
    end_time: NotRequired["capo_cloudformation.types.timestamp.Timestamp"]
    """<p>The time when the event ended.</p>"""
    resource_status: NotRequired[
        "capo_cloudformation.types.resource_status.ResourceStatus"
    ]
    """<p>Current status of the resource.</p>"""
    resource_status_reason: NotRequired[
        "capo_cloudformation.types.resource_status_reason.ResourceStatusReason"
    ]
    """<p>Success or failure message associated with the resource.</p>"""
    resource_properties: NotRequired[
        "capo_cloudformation.types.resource_properties.ResourceProperties"
    ]
    """<p>The properties used to create the resource.</p>"""
    client_request_token: NotRequired[
        "capo_cloudformation.types.client_request_token.ClientRequestToken"
    ]
    """<p>A unique identifier for the request that initiated this operation.</p>"""
    hook_type: NotRequired["capo_cloudformation.types.hook_type.HookType"]
    """<p>The type name of the Hook that was invoked.</p>"""
    hook_status: NotRequired["capo_cloudformation.types.hook_status.HookStatus"]
    """<p>The status of the Hook invocation. </p>"""
    hook_status_reason: NotRequired[
        "capo_cloudformation.types.hook_status_reason.HookStatusReason"
    ]
    """<p>Additional information about the Hook status.</p>"""
    hook_invocation_point: NotRequired[
        "capo_cloudformation.types.hook_invocation_point.HookInvocationPoint"
    ]
    """<p>The point in the operation lifecycle when the Hook was invoked.</p>"""
    hook_failure_mode: NotRequired[
        "capo_cloudformation.types.hook_failure_mode.HookFailureMode"
    ]
    """<p>Specifies how Hook failures are handled.</p>"""
    detailed_status: NotRequired[
        "capo_cloudformation.types.detailed_status.DetailedStatus"
    ]
    """<p>Additional status information about the operation.</p>"""
    validation_failure_mode: NotRequired[
        "capo_cloudformation.types.hook_failure_mode.HookFailureMode"
    ]
    """<p>Specifies how validation failures are handled.</p>"""
    validation_name: NotRequired[
        "capo_cloudformation.types.validation_name.ValidationName"
    ]
    """<p>The name of the validation that was performed.</p>"""
    validation_status: NotRequired[
        "capo_cloudformation.types.validation_status.ValidationStatus"
    ]
    """<p>The status of the validation.</p>"""
    validation_status_reason: NotRequired[
        "capo_cloudformation.types.validation_status_reason.ValidationStatusReason"
    ]
    """<p>Additional information about the validation status.</p>"""
    validation_path: NotRequired[
        "capo_cloudformation.types.validation_path.ValidationPath"
    ]
    """<p>The path within the resource where the validation was applied.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> OperationEvent:
    out: OperationEvent = {}  # type: ignore[typeddict-item]
    child_event_id = el.find("EventId")
    if child_event_id is not None:
        out["event_id"] = str(child_event_id.text or "")
    child_stack_id = el.find("StackId")
    if child_stack_id is not None:
        out["stack_id"] = str(child_stack_id.text or "")
    child_operation_id = el.find("OperationId")
    if child_operation_id is not None:
        out["operation_id"] = str(child_operation_id.text or "")
    child_operation_type = el.find("OperationType")
    if child_operation_type is not None:
        import capo_cloudformation.types.operation_type

        out["operation_type"] = (
            capo_cloudformation.types.operation_type._deserialize_query(
                child_operation_type
            )
        )
    child_operation_status = el.find("OperationStatus")
    if child_operation_status is not None:
        import capo_cloudformation.types.beacon_stack_operation_status

        out["operation_status"] = (
            capo_cloudformation.types.beacon_stack_operation_status._deserialize_query(
                child_operation_status
            )
        )
    child_event_type = el.find("EventType")
    if child_event_type is not None:
        import capo_cloudformation.types.event_type

        out["event_type"] = capo_cloudformation.types.event_type._deserialize_query(
            child_event_type
        )
    child_logical_resource_id = el.find("LogicalResourceId")
    if child_logical_resource_id is not None:
        out["logical_resource_id"] = str(child_logical_resource_id.text or "")
    child_physical_resource_id = el.find("PhysicalResourceId")
    if child_physical_resource_id is not None:
        out["physical_resource_id"] = str(child_physical_resource_id.text or "")
    child_resource_type = el.find("ResourceType")
    if child_resource_type is not None:
        out["resource_type"] = str(child_resource_type.text or "")
    child_timestamp = el.find("Timestamp")
    if child_timestamp is not None:
        import capo_cloudformation.types.timestamp

        out["timestamp"] = capo_cloudformation.types.timestamp._deserialize_query(
            child_timestamp
        )
    child_start_time = el.find("StartTime")
    if child_start_time is not None:
        import capo_cloudformation.types.timestamp

        out["start_time"] = capo_cloudformation.types.timestamp._deserialize_query(
            child_start_time
        )
    child_end_time = el.find("EndTime")
    if child_end_time is not None:
        import capo_cloudformation.types.timestamp

        out["end_time"] = capo_cloudformation.types.timestamp._deserialize_query(
            child_end_time
        )
    child_resource_status = el.find("ResourceStatus")
    if child_resource_status is not None:
        import capo_cloudformation.types.resource_status

        out["resource_status"] = (
            capo_cloudformation.types.resource_status._deserialize_query(
                child_resource_status
            )
        )
    child_resource_status_reason = el.find("ResourceStatusReason")
    if child_resource_status_reason is not None:
        out["resource_status_reason"] = str(child_resource_status_reason.text or "")
    child_resource_properties = el.find("ResourceProperties")
    if child_resource_properties is not None:
        out["resource_properties"] = str(child_resource_properties.text or "")
    child_client_request_token = el.find("ClientRequestToken")
    if child_client_request_token is not None:
        out["client_request_token"] = str(child_client_request_token.text or "")
    child_hook_type = el.find("HookType")
    if child_hook_type is not None:
        out["hook_type"] = str(child_hook_type.text or "")
    child_hook_status = el.find("HookStatus")
    if child_hook_status is not None:
        import capo_cloudformation.types.hook_status

        out["hook_status"] = capo_cloudformation.types.hook_status._deserialize_query(
            child_hook_status
        )
    child_hook_status_reason = el.find("HookStatusReason")
    if child_hook_status_reason is not None:
        out["hook_status_reason"] = str(child_hook_status_reason.text or "")
    child_hook_invocation_point = el.find("HookInvocationPoint")
    if child_hook_invocation_point is not None:
        import capo_cloudformation.types.hook_invocation_point

        out["hook_invocation_point"] = (
            capo_cloudformation.types.hook_invocation_point._deserialize_query(
                child_hook_invocation_point
            )
        )
    child_hook_failure_mode = el.find("HookFailureMode")
    if child_hook_failure_mode is not None:
        import capo_cloudformation.types.hook_failure_mode

        out["hook_failure_mode"] = (
            capo_cloudformation.types.hook_failure_mode._deserialize_query(
                child_hook_failure_mode
            )
        )
    child_detailed_status = el.find("DetailedStatus")
    if child_detailed_status is not None:
        import capo_cloudformation.types.detailed_status

        out["detailed_status"] = (
            capo_cloudformation.types.detailed_status._deserialize_query(
                child_detailed_status
            )
        )
    child_validation_failure_mode = el.find("ValidationFailureMode")
    if child_validation_failure_mode is not None:
        import capo_cloudformation.types.hook_failure_mode

        out["validation_failure_mode"] = (
            capo_cloudformation.types.hook_failure_mode._deserialize_query(
                child_validation_failure_mode
            )
        )
    child_validation_name = el.find("ValidationName")
    if child_validation_name is not None:
        out["validation_name"] = str(child_validation_name.text or "")
    child_validation_status = el.find("ValidationStatus")
    if child_validation_status is not None:
        import capo_cloudformation.types.validation_status

        out["validation_status"] = (
            capo_cloudformation.types.validation_status._deserialize_query(
                child_validation_status
            )
        )
    child_validation_status_reason = el.find("ValidationStatusReason")
    if child_validation_status_reason is not None:
        out["validation_status_reason"] = str(child_validation_status_reason.text or "")
    child_validation_path = el.find("ValidationPath")
    if child_validation_path is not None:
        out["validation_path"] = str(child_validation_path.text or "")
    return out
