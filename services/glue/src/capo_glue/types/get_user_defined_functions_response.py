"""Generated from Smithy shape ``com.amazonaws.glue#GetUserDefinedFunctionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.token
    import capo_glue.types.user_defined_function_list


class GetUserDefinedFunctionsResponse(TypedDict, closed=True):
    user_defined_functions: NotRequired[
        "capo_glue.types.user_defined_function_list.UserDefinedFunctionList"
    ]
    """<p>A list of requested function definitions.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, if the list of functions returned does not include the last requested function.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetUserDefinedFunctionsResponse:
    out: GetUserDefinedFunctionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserDefinedFunctions") is not None:
        import capo_glue.types.user_defined_function_list

        out["user_defined_functions"] = (
            capo_glue.types.user_defined_function_list._deserialize_aws_json_1_1(
                data["UserDefinedFunctions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
