"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#ListSuiteRunsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.max_results
    import capo_iotdeviceadvisor.types.suite_definition_version
    import capo_iotdeviceadvisor.types.token
    import capo_iotdeviceadvisor.types.uuid


class ListSuiteRunsRequest(TypedDict, closed=True):
    suite_definition_id: NotRequired["capo_iotdeviceadvisor.types.uuid.UUID"]
    """<p>Lists the test suite runs of the specified test suite based on suite definition ID.</p>"""
    suite_definition_version: NotRequired[
        "capo_iotdeviceadvisor.types.suite_definition_version.SuiteDefinitionVersion"
    ]
    """<p>Must be passed along with <code>suiteDefinitionId</code>. Lists the test suite runs of the specified test suite based on suite definition version.</p>"""
    max_results: NotRequired["capo_iotdeviceadvisor.types.max_results.MaxResults"]
    """<p>The maximum number of results to return at once.</p>"""
    next_token: NotRequired["capo_iotdeviceadvisor.types.token.Token"]
    """<p>A token to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSuiteRunsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSuiteRunsRequest:
    out: ListSuiteRunsRequest = {}  # type: ignore[typeddict-item]
    if data.get("suiteDefinitionId") is not None:
        out["suite_definition_id"] = data["suiteDefinitionId"]
    if data.get("suiteDefinitionVersion") is not None:
        out["suite_definition_version"] = data["suiteDefinitionVersion"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
