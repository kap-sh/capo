"""Generated from Smithy shape ``com.amazonaws.panorama#ListApplicationInstanceDependenciesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.application_instance_id
    import capo_panorama.types.max_size25
    import capo_panorama.types.next_token


class ListApplicationInstanceDependenciesRequest(TypedDict, closed=True):
    application_instance_id: (
        "capo_panorama.types.application_instance_id.ApplicationInstanceId"
    )
    """<p>The application instance's ID.</p>"""
    max_results: "capo_panorama.types.max_size25.MaxSize25"
    """<p>The maximum number of application instance dependencies to return in one page of results.</p>"""
    next_token: NotRequired["capo_panorama.types.next_token.NextToken"]
    """<p>Specify the pagination token from a previous request to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListApplicationInstanceDependenciesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListApplicationInstanceDependenciesRequest:
    out: ListApplicationInstanceDependenciesRequest = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationInstanceId") is not None:
        out["application_instance_id"] = data["ApplicationInstanceId"]
    else:
        out["application_instance_id"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    else:
        out["max_results"] = 0
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
