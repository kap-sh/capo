"""Generated from Smithy shape ``com.amazonaws.panorama#ListPackagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.next_token
    import capo_panorama.types.package_list


class ListPackagesResponse(TypedDict, closed=True):
    packages: NotRequired["capo_panorama.types.package_list.PackageList"]
    """<p>A list of packages.</p>"""
    next_token: NotRequired["capo_panorama.types.next_token.NextToken"]
    """<p>A pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPackagesResponse:
    out: ListPackagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Packages") is not None:
        import capo_panorama.types.package_list

        out["packages"] = capo_panorama.types.package_list._deserialize_json(
            data["Packages"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
