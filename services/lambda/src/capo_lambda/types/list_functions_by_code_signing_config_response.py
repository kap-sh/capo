"""Generated from Smithy shape ``com.amazonaws.lambda#ListFunctionsByCodeSigningConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.function_arn_list
    import capo_lambda.types.string


class ListFunctionsByCodeSigningConfigResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_lambda.types.string.String"]
    """<p>The pagination token that's included if more results are available.</p>"""
    function_arns: NotRequired["capo_lambda.types.function_arn_list.FunctionArnList"]
    """<p>The function ARNs. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListFunctionsByCodeSigningConfigResponse:
    out: ListFunctionsByCodeSigningConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("FunctionArns") is not None:
        import capo_lambda.types.function_arn_list

        out["function_arns"] = capo_lambda.types.function_arn_list._deserialize_json(
            data["FunctionArns"]
        )
    return out
