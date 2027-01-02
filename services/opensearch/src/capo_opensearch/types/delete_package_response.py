"""Generated from Smithy shape ``com.amazonaws.opensearch#DeletePackageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.package_details


class DeletePackageResponse(TypedDict, closed=True):
    package_details: NotRequired["capo_opensearch.types.package_details.PackageDetails"]
    """<p> Information about the deleted package.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeletePackageResponse:
    out: DeletePackageResponse = {}  # type: ignore[typeddict-item]
    if data.get("PackageDetails") is not None:
        import capo_opensearch.types.package_details

        out["package_details"] = (
            capo_opensearch.types.package_details._deserialize_json(
                data["PackageDetails"]
            )
        )
    return out
