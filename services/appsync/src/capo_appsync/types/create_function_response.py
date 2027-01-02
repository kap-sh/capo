"""Generated from Smithy shape ``com.amazonaws.appsync#CreateFunctionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.function_configuration


class CreateFunctionResponse(TypedDict, closed=True):
    function_configuration: NotRequired[
        "capo_appsync.types.function_configuration.FunctionConfiguration"
    ]
    """<p>The <code>Function</code> object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateFunctionResponse:
    out: CreateFunctionResponse = {}  # type: ignore[typeddict-item]
    if data.get("functionConfiguration") is not None:
        import capo_appsync.types.function_configuration

        out["function_configuration"] = (
            capo_appsync.types.function_configuration._deserialize_json(
                data["functionConfiguration"]
            )
        )
    return out
