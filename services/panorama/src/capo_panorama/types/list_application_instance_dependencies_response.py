"""Generated from Smithy shape ``com.amazonaws.panorama#ListApplicationInstanceDependenciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.next_token
    import capo_panorama.types.package_objects


class ListApplicationInstanceDependenciesResponse(TypedDict, closed=True):
    package_objects: NotRequired["capo_panorama.types.package_objects.PackageObjects"]
    """<p>A list of package objects.</p>"""
    next_token: NotRequired["capo_panorama.types.next_token.NextToken"]
    """<p>A pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApplicationInstanceDependenciesResponse:
    out: ListApplicationInstanceDependenciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("PackageObjects") is not None:
        import capo_panorama.types.package_objects

        out["package_objects"] = capo_panorama.types.package_objects._deserialize_json(
            data["PackageObjects"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
