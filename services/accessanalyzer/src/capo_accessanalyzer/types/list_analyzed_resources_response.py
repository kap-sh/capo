"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#ListAnalyzedResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.analyzed_resources_list
    import capo_accessanalyzer.types.token


class ListAnalyzedResourcesResponse(TypedDict, closed=True):
    analyzed_resources: (
        "capo_accessanalyzer.types.analyzed_resources_list.AnalyzedResourcesList"
    )
    """<p>A list of resources that were analyzed.</p>"""
    next_token: NotRequired["capo_accessanalyzer.types.token.Token"]
    """<p>A token used for pagination of results returned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAnalyzedResourcesResponse:
    out: ListAnalyzedResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("analyzedResources") is not None:
        import capo_accessanalyzer.types.analyzed_resources_list

        out["analyzed_resources"] = (
            capo_accessanalyzer.types.analyzed_resources_list._deserialize_json(
                data["analyzedResources"]
            )
        )
    else:
        out["analyzed_resources"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
