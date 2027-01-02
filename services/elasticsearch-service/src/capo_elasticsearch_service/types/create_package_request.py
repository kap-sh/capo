"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#CreatePackageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.package_description
    import capo_elasticsearch_service.types.package_name
    import capo_elasticsearch_service.types.package_source
    import capo_elasticsearch_service.types.package_type


class CreatePackageRequest(TypedDict, closed=True):
    package_name: "capo_elasticsearch_service.types.package_name.PackageName"
    """<p>Unique identifier for the package.</p>"""
    package_type: "capo_elasticsearch_service.types.package_type.PackageType"
    """<p>Type of package. Currently supports only TXT-DICTIONARY.</p>"""
    package_description: NotRequired[
        "capo_elasticsearch_service.types.package_description.PackageDescription"
    ]
    """<p>Description of the package.</p>"""
    package_source: "capo_elasticsearch_service.types.package_source.PackageSource"
    """<p>The customer S3 location <code>PackageSource</code> for importing the package.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreatePackageRequest) -> dict:
    out: dict = {}
    out["PackageName"] = value["package_name"]
    import capo_elasticsearch_service.types.package_type

    out["PackageType"] = capo_elasticsearch_service.types.package_type._serialize_json(
        value["package_type"]
    )
    if "package_description" in value:
        out["PackageDescription"] = value["package_description"]
    import capo_elasticsearch_service.types.package_source

    out["PackageSource"] = (
        capo_elasticsearch_service.types.package_source._serialize_json(
            value["package_source"]
        )
    )
    return out
