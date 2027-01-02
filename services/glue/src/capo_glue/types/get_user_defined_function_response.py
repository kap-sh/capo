"""Generated from Smithy shape ``com.amazonaws.glue#GetUserDefinedFunctionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.user_defined_function


class GetUserDefinedFunctionResponse(TypedDict, closed=True):
    user_defined_function: NotRequired[
        "capo_glue.types.user_defined_function.UserDefinedFunction"
    ]
    """<p>The requested function definition.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetUserDefinedFunctionResponse:
    out: GetUserDefinedFunctionResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserDefinedFunction") is not None:
        import capo_glue.types.user_defined_function

        out["user_defined_function"] = (
            capo_glue.types.user_defined_function._deserialize_aws_json_1_1(
                data["UserDefinedFunction"]
            )
        )
    return out
