"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#ListSuiteRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.suite_runs_list
    import capo_iotdeviceadvisor.types.token


class ListSuiteRunsResponse(TypedDict, closed=True):
    suite_runs_list: NotRequired[
        "capo_iotdeviceadvisor.types.suite_runs_list.SuiteRunsList"
    ]
    """<p>An array of objects that provide summaries of information about the suite runs in the list.</p>"""
    next_token: NotRequired["capo_iotdeviceadvisor.types.token.Token"]
    """<p>A token to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSuiteRunsResponse:
    out: ListSuiteRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("suiteRunsList") is not None:
        import capo_iotdeviceadvisor.types.suite_runs_list

        out["suite_runs_list"] = (
            capo_iotdeviceadvisor.types.suite_runs_list._deserialize_json(
                data["suiteRunsList"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
