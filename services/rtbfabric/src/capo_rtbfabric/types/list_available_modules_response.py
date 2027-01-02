"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ListAvailableModulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.available_module_summary_list


class ListAvailableModulesResponse(TypedDict, closed=True):
    modules: (
        "capo_rtbfabric.types.available_module_summary_list.AvailableModuleSummaryList"
    )
    """<p>The modules on this page, newest first.</p>"""
    next_token: NotRequired["str"]
    """<p>If nextToken is returned, there are more results available. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours; using an expired token fails with ValidationException.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAvailableModulesResponse:
    out: ListAvailableModulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("modules") is not None:
        import capo_rtbfabric.types.available_module_summary_list

        out["modules"] = (
            capo_rtbfabric.types.available_module_summary_list._deserialize_json(
                data["modules"]
            )
        )
    else:
        out["modules"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
