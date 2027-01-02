"""Generated from Smithy shape ``com.amazonaws.redshift#ModifyCustomDomainAssociationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.custom_domain_certificate_arn_string
    import capo_redshift.types.custom_domain_name_string
    import capo_redshift.types.string


class ModifyCustomDomainAssociationMessage(TypedDict, closed=True):
    custom_domain_name: NotRequired[
        "capo_redshift.types.custom_domain_name_string.CustomDomainNameString"
    ]
    """<p>The custom domain name for a changed custom domain association.</p>"""
    custom_domain_certificate_arn: NotRequired[
        "capo_redshift.types.custom_domain_certificate_arn_string.CustomDomainCertificateArnString"
    ]
    """<p>The certificate Amazon Resource Name (ARN) for the changed custom domain association.</p>"""
    cluster_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The identifier of the cluster to change a custom domain association for.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyCustomDomainAssociationMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "custom_domain_name" in value:
        pairs.append(
            (f"{key_prefix}CustomDomainName", str(value["custom_domain_name"]))
        )
    if "custom_domain_certificate_arn" in value:
        pairs.append(
            (
                f"{key_prefix}CustomDomainCertificateArn",
                str(value["custom_domain_certificate_arn"]),
            )
        )
    if "cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}ClusterIdentifier", str(value["cluster_identifier"]))
        )
