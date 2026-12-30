"""Generated from Smithy shape ``com.amazonaws.opensearch#UpdatePackageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.package_details


class UpdatePackageResponse(TypedDict, closed=True):
    package_details: NotRequired["capo_opensearch.types.package_details.PackageDetails"]
    """<p>Information about a package.</p>"""


# --- restJson1 ser/de ---
def deserialize_json(data: dict) -> UpdatePackageResponse:
    out: UpdatePackageResponse = {}  # type: ignore[typeddict-item]
    if data.get("PackageDetails") is not None:
        import capo_opensearch.types.package_details

        out["package_details"] = capo_opensearch.types.package_details.deserialize_json(
            data["PackageDetails"]
        )
    return out
