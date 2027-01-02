"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DescribeBotVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.numerical_bot_version


class DescribeBotVersionRequest(TypedDict, closed=True):
    bot_id: "capo_lex_models_v2.types.id.Id"
    """<p>The identifier of the bot containing the version to return metadata for.</p>"""
    bot_version: "capo_lex_models_v2.types.numerical_bot_version.NumericalBotVersion"
    """<p>The version of the bot to return metadata for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeBotVersionRequest) -> dict:
    out: dict = {}
    return out
