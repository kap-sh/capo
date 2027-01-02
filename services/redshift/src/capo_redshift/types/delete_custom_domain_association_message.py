"""Generated from Smithy shape ``com.amazonaws.redshift#DeleteCustomDomainAssociationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.custom_domain_name_string
    import capo_redshift.types.string


class DeleteCustomDomainAssociationMessage(TypedDict, closed=True):
    cluster_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The identifier of the cluster to delete a custom domain association for.</p>"""
    custom_domain_name: NotRequired[
        "capo_redshift.types.custom_domain_name_string.CustomDomainNameString"
    ]
    """<p>The custom domain name for the custom domain association.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteCustomDomainAssociationMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}ClusterIdentifier", str(value["cluster_identifier"]))
        )
    if "custom_domain_name" in value:
        pairs.append(
            (f"{key_prefix}CustomDomainName", str(value["custom_domain_name"]))
        )
