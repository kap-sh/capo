"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#CodeHookSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_lex_models_v2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lex_models_v2.types.lambda_code_hook


class CodeHookSpecification(TypedDict, closed=True):
    lambda_code_hook: "capo_lex_models_v2.types.lambda_code_hook.LambdaCodeHook"


# --- restJson1 ser/de ---
def _serialize_json(value: CodeHookSpecification) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.lambda_code_hook

    out["lambdaCodeHook"] = capo_lex_models_v2.types.lambda_code_hook._serialize_json(
        value["lambda_code_hook"]
    )
    return out


def _deserialize_json(data: dict) -> CodeHookSpecification:
    out: CodeHookSpecification = {}  # type: ignore[typeddict-item]
    if data.get("lambdaCodeHook") is not None:
        import capo_lex_models_v2.types.lambda_code_hook

        out["lambda_code_hook"] = (
            capo_lex_models_v2.types.lambda_code_hook._deserialize_json(
                data["lambdaCodeHook"]
            )
        )
    else:
        raise DeserializationError("CodeHookSpecification.lambda_code_hook required")
    return out
