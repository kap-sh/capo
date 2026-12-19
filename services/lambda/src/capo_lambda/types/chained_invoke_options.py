"""Generated from Smithy shape ``com.amazonaws.lambda#ChainedInvokeOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.client_context
    import capo_lambda.types.namespaced_function_name
    import capo_lambda.types.tenant_id
    import capo_lambda.types.x_amzn_trace_id


class ChainedInvokeOptions(TypedDict, closed=True):
    function_name: "capo_lambda.types.namespaced_function_name.NamespacedFunctionName"
    """<p>The name or ARN of the Lambda function to invoke.</p>"""
    tenant_id: NotRequired["capo_lambda.types.tenant_id.TenantId"]
    """<p>The tenant identifier for the chained invocation.</p>"""
    client_context: NotRequired["capo_lambda.types.client_context.ClientContext"]
    """<p>Up to 3,583 bytes of base64-encoded data about the invoking durable function to pass to the invoked function in the context object.</p>"""
    x_amzn_trace_id: NotRequired["capo_lambda.types.x_amzn_trace_id.XAmznTraceId"]
    """<p>The X-Ray trace header to use when starting the chained invocation. This parameter is optional. If you omit this value, the child invocation inherits the parent durable execution's trace header.</p> <p>Specify this value on the <code>START</code> update for the chained invocation operation. For more information about the header format, see <a href="https://docs.aws.amazon.com/xray/latest/devguide/xray-concepts.html#xray-concepts-tracingheader">Tracing header</a> in the <i>X-Ray Developer Guide</i>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ChainedInvokeOptions) -> dict:
    out: dict = {}
    out["FunctionName"] = value["function_name"]
    if "tenant_id" in value:
        out["TenantId"] = value["tenant_id"]
    if "client_context" in value:
        out["ClientContext"] = value["client_context"]
    if "x_amzn_trace_id" in value:
        out["XAmznTraceId"] = value["x_amzn_trace_id"]
    return out


def deserialize_json(data: dict) -> ChainedInvokeOptions:
    out: ChainedInvokeOptions = {}  # type: ignore[typeddict-item]
    if data.get("FunctionName") is not None:
        out["function_name"] = data["FunctionName"]
    else:
        out["function_name"] = ""
    if data.get("TenantId") is not None:
        out["tenant_id"] = data["TenantId"]
    if data.get("ClientContext") is not None:
        out["client_context"] = data["ClientContext"]
    if data.get("XAmznTraceId") is not None:
        out["x_amzn_trace_id"] = data["XAmznTraceId"]
    return out
