"""Generated from Smithy shape ``com.amazonaws.iot#ListPackagesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.package_catalog_max_results


class ListPackagesRequest(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_iot.types.package_catalog_max_results.PackageCatalogMaxResults"
    ]
    """<p>The maximum number of results returned at one time.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListPackagesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListPackagesRequest:
    out: ListPackagesRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
