"""Generated from Smithy shape ``com.amazonaws.lambda#AccountLimit``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.integer
    import capo_lambda.types.long
    import capo_lambda.types.unreserved_concurrent_executions


class AccountLimit(TypedDict, closed=True):
    total_code_size: "capo_lambda.types.long.Long"
    """<p>The amount of storage space that you can use for all deployment packages and layer archives.</p>"""
    code_size_unzipped: "capo_lambda.types.long.Long"
    """<p>The maximum size of a function's deployment package and layers when they're extracted.</p>"""
    code_size_zipped: "capo_lambda.types.long.Long"
    """<p>The maximum size of a deployment package when it's uploaded directly to Lambda. Use Amazon S3 for larger files.</p>"""
    concurrent_executions: "capo_lambda.types.integer.Integer"
    """<p>The maximum number of simultaneous function executions.</p>"""
    unreserved_concurrent_executions: NotRequired[
        "capo_lambda.types.unreserved_concurrent_executions.UnreservedConcurrentExecutions"
    ]
    """<p>The maximum number of simultaneous function executions, minus the capacity that's reserved for individual functions with <a>PutFunctionConcurrency</a>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountLimit:
    out: AccountLimit = {}  # type: ignore[typeddict-item]
    if data.get("TotalCodeSize") is not None:
        out["total_code_size"] = data["TotalCodeSize"]
    else:
        out["total_code_size"] = 0
    if data.get("CodeSizeUnzipped") is not None:
        out["code_size_unzipped"] = data["CodeSizeUnzipped"]
    else:
        out["code_size_unzipped"] = 0
    if data.get("CodeSizeZipped") is not None:
        out["code_size_zipped"] = data["CodeSizeZipped"]
    else:
        out["code_size_zipped"] = 0
    if data.get("ConcurrentExecutions") is not None:
        out["concurrent_executions"] = data["ConcurrentExecutions"]
    else:
        out["concurrent_executions"] = 0
    if data.get("UnreservedConcurrentExecutions") is not None:
        out["unreserved_concurrent_executions"] = data["UnreservedConcurrentExecutions"]
    return out
