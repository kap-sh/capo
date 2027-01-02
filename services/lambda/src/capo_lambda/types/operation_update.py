"""Generated from Smithy shape ``com.amazonaws.lambda#OperationUpdate``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.callback_options
    import capo_lambda.types.chained_invoke_options
    import capo_lambda.types.context_options
    import capo_lambda.types.error_object
    import capo_lambda.types.operation_action
    import capo_lambda.types.operation_id
    import capo_lambda.types.operation_name
    import capo_lambda.types.operation_payload
    import capo_lambda.types.operation_sub_type
    import capo_lambda.types.operation_type
    import capo_lambda.types.step_options
    import capo_lambda.types.wait_options


class OperationUpdate(TypedDict, closed=True):
    id: "capo_lambda.types.operation_id.OperationId"
    """<p>The unique identifier for this operation.</p>"""
    parent_id: NotRequired["capo_lambda.types.operation_id.OperationId"]
    """<p>The unique identifier of the parent operation, if this operation is running within a child context.</p>"""
    name: NotRequired["capo_lambda.types.operation_name.OperationName"]
    """<p>The customer-provided name for this operation.</p>"""
    type: "capo_lambda.types.operation_type.OperationType"
    """<p>The type of operation to update.</p>"""
    sub_type: NotRequired["capo_lambda.types.operation_sub_type.OperationSubType"]
    """<p>The subtype of the operation, providing additional categorization.</p>"""
    action: "capo_lambda.types.operation_action.OperationAction"
    """<p>The action to take on the operation.</p>"""
    payload: NotRequired["capo_lambda.types.operation_payload.OperationPayload"]
    """<p>The payload for successful operations. The maximum payload size is 6 MB for synchronous <code>EXECUTION</code> operations (RequestResponse invocationType), and 1 MB for asynchronous <code>EXECUTION</code> (Event invocationType), <code>CHAINED_INVOKE</code>, <code>CONTEXT</code>, <code>STEP</code>, <code>WAIT</code>, and <code>CALLBACK</code> operations.</p>"""
    error: NotRequired["capo_lambda.types.error_object.ErrorObject"]
    """<p>The error information for failed operations. The combined size of all error fields is limited to 1 MB.</p>"""
    context_options: NotRequired["capo_lambda.types.context_options.ContextOptions"]
    """<p>Options for context operations.</p>"""
    step_options: NotRequired["capo_lambda.types.step_options.StepOptions"]
    """<p>Options for step operations.</p>"""
    wait_options: NotRequired["capo_lambda.types.wait_options.WaitOptions"]
    """<p>Options for wait operations.</p>"""
    callback_options: NotRequired["capo_lambda.types.callback_options.CallbackOptions"]
    chained_invoke_options: NotRequired[
        "capo_lambda.types.chained_invoke_options.ChainedInvokeOptions"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: OperationUpdate) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    if "parent_id" in value:
        out["ParentId"] = value["parent_id"]
    if "name" in value:
        out["Name"] = value["name"]
    import capo_lambda.types.operation_type

    out["Type"] = capo_lambda.types.operation_type._serialize_json(value["type"])
    if "sub_type" in value:
        out["SubType"] = value["sub_type"]
    import capo_lambda.types.operation_action

    out["Action"] = capo_lambda.types.operation_action._serialize_json(value["action"])
    if "payload" in value:
        out["Payload"] = value["payload"]
    if "error" in value:
        import capo_lambda.types.error_object

        out["Error"] = capo_lambda.types.error_object._serialize_json(value["error"])
    if "context_options" in value:
        import capo_lambda.types.context_options

        out["ContextOptions"] = capo_lambda.types.context_options._serialize_json(
            value["context_options"]
        )
    if "step_options" in value:
        import capo_lambda.types.step_options

        out["StepOptions"] = capo_lambda.types.step_options._serialize_json(
            value["step_options"]
        )
    if "wait_options" in value:
        import capo_lambda.types.wait_options

        out["WaitOptions"] = capo_lambda.types.wait_options._serialize_json(
            value["wait_options"]
        )
    if "callback_options" in value:
        import capo_lambda.types.callback_options

        out["CallbackOptions"] = capo_lambda.types.callback_options._serialize_json(
            value["callback_options"]
        )
    if "chained_invoke_options" in value:
        import capo_lambda.types.chained_invoke_options

        out["ChainedInvokeOptions"] = (
            capo_lambda.types.chained_invoke_options._serialize_json(
                value["chained_invoke_options"]
            )
        )
    return out


def _redact_sensitive(value: OperationUpdate) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payload" in value:
        out["payload"] = "*** Sensitive Data Redacted ***"
    if "error" in value:
        import capo_lambda.types.error_object

        out["error"] = capo_lambda.types.error_object._redact_sensitive(value["error"])
    return out
