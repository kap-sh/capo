"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#CreatePackageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.package_details


class CreatePackageResponse(TypedDict, closed=True):
    package_details: NotRequired[
        "capo_elasticsearch_service.types.package_details.PackageDetails"
    ]
    """<p>Information about the package <code>PackageDetails</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePackageResponse:
    out: CreatePackageResponse = {}  # type: ignore[typeddict-item]
    if data.get("PackageDetails") is not None:
        import capo_elasticsearch_service.types.package_details

        out["package_details"] = (
            capo_elasticsearch_service.types.package_details._deserialize_json(
                data["PackageDetails"]
            )
        )
    return out
