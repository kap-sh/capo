"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotAliasLocaleSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.boolean
    import capo_lex_models_v2.types.code_hook_specification


class BotAliasLocaleSettings(TypedDict, closed=True):
    enabled: "capo_lex_models_v2.types.boolean.Boolean"
    """<p>Determines whether the locale is enabled for the bot. If the value is <code>false</code>, the locale isn't available for use.</p>"""
    code_hook_specification: NotRequired[
        "capo_lex_models_v2.types.code_hook_specification.CodeHookSpecification"
    ]
    """<p>Specifies the Lambda function that should be used in the locale.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BotAliasLocaleSettings) -> dict:
    out: dict = {}
    out["enabled"] = value.get("enabled", False)
    if "code_hook_specification" in value:
        import capo_lex_models_v2.types.code_hook_specification

        out["codeHookSpecification"] = (
            capo_lex_models_v2.types.code_hook_specification._serialize_json(
                value["code_hook_specification"]
            )
        )
    return out


def _deserialize_json(data: dict) -> BotAliasLocaleSettings:
    out: BotAliasLocaleSettings = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    else:
        out["enabled"] = False
    if data.get("codeHookSpecification") is not None:
        import capo_lex_models_v2.types.code_hook_specification

        out["code_hook_specification"] = (
            capo_lex_models_v2.types.code_hook_specification._deserialize_json(
                data["codeHookSpecification"]
            )
        )
    return out
