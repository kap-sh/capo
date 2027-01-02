"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsIntentNodeSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_node_count
    import capo_lex_models_v2.types.analytics_node_level
    import capo_lex_models_v2.types.analytics_node_type
    import capo_lex_models_v2.types.analytics_path
    import capo_lex_models_v2.types.name


class AnalyticsIntentNodeSummary(TypedDict, closed=True):
    intent_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The name of the intent at the end of the requested path.</p>"""
    intent_path: NotRequired["capo_lex_models_v2.types.analytics_path.AnalyticsPath"]
    """<p>The path.</p>"""
    intent_count: NotRequired[
        "capo_lex_models_v2.types.analytics_node_count.AnalyticsNodeCount"
    ]
    """<p>The total number of sessions that follow the given path to the given intent.</p>"""
    intent_level: NotRequired[
        "capo_lex_models_v2.types.analytics_node_level.AnalyticsNodeLevel"
    ]
    """<p>The number of intents up to and including the requested path.</p>"""
    node_type: NotRequired[
        "capo_lex_models_v2.types.analytics_node_type.AnalyticsNodeType"
    ]
    """<p>Specifies whether the node is the end of a path (<code>Exit</code>) or not (<code>Inner</code>).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalyticsIntentNodeSummary:
    out: AnalyticsIntentNodeSummary = {}  # type: ignore[typeddict-item]
    if data.get("intentName") is not None:
        out["intent_name"] = data["intentName"]
    if data.get("intentPath") is not None:
        out["intent_path"] = data["intentPath"]
    if data.get("intentCount") is not None:
        out["intent_count"] = data["intentCount"]
    if data.get("intentLevel") is not None:
        out["intent_level"] = data["intentLevel"]
    if data.get("nodeType") is not None:
        import capo_lex_models_v2.types.analytics_node_type

        out["node_type"] = (
            capo_lex_models_v2.types.analytics_node_type._deserialize_json(
                data["nodeType"]
            )
        )
    return out
