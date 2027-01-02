"""Generated from Smithy shape ``com.amazonaws.opensearch#AssociatePackageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.package_association_configuration
    import capo_opensearch.types.package_id
    import capo_opensearch.types.package_id_list


class AssociatePackageRequest(TypedDict, closed=True):
    package_id: "capo_opensearch.types.package_id.PackageID"
    """<p>Internal ID of the package to associate with a domain. Use <code>DescribePackages</code> to find this value. </p>"""
    domain_name: "capo_opensearch.types.domain_name.DomainName"
    """<p>Name of the domain to associate the package with.</p>"""
    prerequisite_package_id_list: NotRequired[
        "capo_opensearch.types.package_id_list.PackageIDList"
    ]
    """<p>A list of package IDs that must be associated with the domain before the package specified in the request can be associated.</p>"""
    association_configuration: NotRequired[
        "capo_opensearch.types.package_association_configuration.PackageAssociationConfiguration"
    ]
    """<p>The configuration for associating a package with an Amazon OpenSearch Service domain.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociatePackageRequest) -> dict:
    out: dict = {}
    if "prerequisite_package_id_list" in value:
        import capo_opensearch.types.package_id_list

        out["PrerequisitePackageIDList"] = (
            capo_opensearch.types.package_id_list._serialize_json(
                value["prerequisite_package_id_list"]
            )
        )
    if "association_configuration" in value:
        import capo_opensearch.types.package_association_configuration

        out["AssociationConfiguration"] = (
            capo_opensearch.types.package_association_configuration._serialize_json(
                value["association_configuration"]
            )
        )
    return out
