"""Generated from Smithy shape ``com.amazonaws.connect#ListLambdaFunctionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.function_arns_list
    import capo_connect.types.next_token


class ListLambdaFunctionsResponse(TypedDict, closed=True):
    lambda_functions: NotRequired[
        "capo_connect.types.function_arns_list.FunctionArnsList"
    ]
    """<p>The Lambdafunction ARNs associated with the specified instance.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLambdaFunctionsResponse:
    out: ListLambdaFunctionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LambdaFunctions") is not None:
        import capo_connect.types.function_arns_list

        out["lambda_functions"] = (
            capo_connect.types.function_arns_list._deserialize_json(
                data["LambdaFunctions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
