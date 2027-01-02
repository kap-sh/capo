"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#ListPluginsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.next_token
    import capo_migrationhuborchestrator.types.plugin_summaries


class ListPluginsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_migrationhuborchestrator.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""
    plugins: NotRequired[
        "capo_migrationhuborchestrator.types.plugin_summaries.PluginSummaries"
    ]
    """<p>Migration Hub Orchestrator plugins.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPluginsResponse:
    out: ListPluginsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("plugins") is not None:
        import capo_migrationhuborchestrator.types.plugin_summaries

        out["plugins"] = (
            capo_migrationhuborchestrator.types.plugin_summaries._deserialize_json(
                data["plugins"]
            )
        )
    return out
