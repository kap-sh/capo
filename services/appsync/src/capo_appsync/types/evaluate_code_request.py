"""Generated from Smithy shape ``com.amazonaws.appsync#EvaluateCodeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.app_sync_runtime
    import capo_appsync.types.code
    import capo_appsync.types.context
    import capo_appsync.types.string


class EvaluateCodeRequest(TypedDict, closed=True):
    runtime: "capo_appsync.types.app_sync_runtime.AppSyncRuntime"
    """<p>The runtime to be used when evaluating the code. Currently, only the <code>APPSYNC_JS</code> runtime is supported.</p>"""
    code: "capo_appsync.types.code.Code"
    """<p>The code definition to be evaluated. Note that <code>code</code> and <code>runtime</code> are both required for this action. The <code>runtime</code> value must be <code>APPSYNC_JS</code>.</p>"""
    context: "capo_appsync.types.context.Context"
    """<p>The map that holds all of the contextual information for your resolver invocation. A <code>context</code> is required for this action.</p>"""
    function: NotRequired["capo_appsync.types.string.String"]
    """<p>The function within the code to be evaluated. If provided, the valid values are <code>request</code> and <code>response</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluateCodeRequest) -> dict:
    out: dict = {}
    import capo_appsync.types.app_sync_runtime

    out["runtime"] = capo_appsync.types.app_sync_runtime._serialize_json(
        value["runtime"]
    )
    out["code"] = value["code"]
    out["context"] = value["context"]
    if "function" in value:
        out["function"] = value["function"]
    return out
