"""Generated from Smithy shape ``com.amazonaws.wafv2#FilterSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.filter_string


class FilterSource(TypedDict, closed=True):
    bot_category: NotRequired["capo_wafv2.types.filter_string.FilterString"]
    """<p>The bot category that was used to filter the results. For example, <code>ai</code> or <code>search_engine</code>.</p>"""
    bot_organization: NotRequired["capo_wafv2.types.filter_string.FilterString"]
    """<p>The bot organization that was used to filter the results. For example, <code>OpenAI</code> or <code>Google</code>.</p>"""
    bot_name: NotRequired["capo_wafv2.types.filter_string.FilterString"]
    """<p>The bot name that was used to filter the results. For example, <code>gptbot</code> or <code>googlebot</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FilterSource:
    out: FilterSource = {}  # type: ignore[typeddict-item]
    if data.get("BotCategory") is not None:
        out["bot_category"] = data["BotCategory"]
    if data.get("BotOrganization") is not None:
        out["bot_organization"] = data["BotOrganization"]
    if data.get("BotName") is not None:
        out["bot_name"] = data["BotName"]
    return out
