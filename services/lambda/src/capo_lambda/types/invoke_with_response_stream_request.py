"""Generated from Smithy shape ``com.amazonaws.lambda#InvokeWithResponseStreamRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.blob
    import capo_lambda.types.log_type
    import capo_lambda.types.namespaced_function_name
    import capo_lambda.types.numeric_latest_published_or_alias_qualifier
    import capo_lambda.types.response_streaming_invocation_type
    import capo_lambda.types.string
    import capo_lambda.types.tenant_id


class InvokeWithResponseStreamRequest(TypedDict, closed=True):
    function_name: "capo_lambda.types.namespaced_function_name.NamespacedFunctionName"
    """<p>The name or ARN of the Lambda function.</p> <p class="title"> <b>Name formats</b> </p> <ul> <li> <p> <b>Function name</b> – <code>my-function</code>.</p> </li> <li> <p> <b>Function ARN</b> – <code>arn:aws:lambda:us-west-2:123456789012:function:my-function</code>.</p> </li> <li> <p> <b>Partial ARN</b> – <code>123456789012:function:my-function</code>.</p> </li> </ul> <p>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.</p>"""
    log_type: NotRequired["capo_lambda.types.log_type.LogType"]
    """<p>Set to <code>Tail</code> to include the execution log in the response. Applies to synchronously invoked functions only.</p>"""
    client_context: NotRequired["capo_lambda.types.string.String"]
    """<p>Up to 3,583 bytes of base64-encoded data about the invoking client to pass to the function in the context object.</p> <p> <code>ClientContext</code> is logged to CloudTrail if you turn on data events.</p>"""
    qualifier: NotRequired[
        "capo_lambda.types.numeric_latest_published_or_alias_qualifier.NumericLatestPublishedOrAliasQualifier"
    ]
    """<p>The alias name.</p>"""
    payload: NotRequired["capo_lambda.types.blob.Blob"]
    """<p>The JSON that you want to provide to your Lambda function as input.</p> <p>You can enter the JSON directly. For example, <code>--payload '{ "key": "value" }'</code>. You can also specify a file path. For example, <code>--payload file://payload.json</code>.</p>"""
    tenant_id: NotRequired["capo_lambda.types.tenant_id.TenantId"]
    """<p>The identifier of the tenant in a multi-tenant Lambda function.</p>"""
    invocation_type: NotRequired[
        "capo_lambda.types.response_streaming_invocation_type.ResponseStreamingInvocationType"
    ]
    """<p>Use one of the following options:</p> <ul> <li> <p> <code>RequestResponse</code> (default) – Invoke the function synchronously. Keep the connection open until the function returns a response or times out. The API operation response includes the function response and additional data.</p> </li> <li> <p> <code>DryRun</code> – Validate parameter values and verify that the IAM user or role has permission to invoke the function.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: InvokeWithResponseStreamRequest) -> dict:
    out: dict = {}
    if "payload" in value:
        import capo_lambda.types.blob

        out["Payload"] = capo_lambda.types.blob.serialize_json(value["payload"])
    return out


def deserialize_json(data: dict) -> InvokeWithResponseStreamRequest:
    out: InvokeWithResponseStreamRequest = {}  # type: ignore[typeddict-item]
    if data.get("FunctionName") is not None:
        out["function_name"] = data["FunctionName"]
    else:
        out["function_name"] = ""
    if data.get("Qualifier") is not None:
        out["qualifier"] = data["Qualifier"]
    if data.get("Payload") is not None:
        import capo_lambda.types.blob

        out["payload"] = capo_lambda.types.blob.deserialize_json(data["Payload"])
    return out


def redact_sensitive(value: InvokeWithResponseStreamRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payload" in value:
        out["payload"] = "*** Sensitive Data Redacted ***"
    return out
