"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalysisScope``."""

from typing import Literal, TypeAlias

"""<p>The scope of analysis to perform on the bot.</p> <p>Valid values include:</p> <ul> <li> <p> <code>BotLocale</code> </p> </li> </ul>"""
AnalysisScope: TypeAlias = Literal["BotLocale",]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalysisScope) -> str:
    return value
