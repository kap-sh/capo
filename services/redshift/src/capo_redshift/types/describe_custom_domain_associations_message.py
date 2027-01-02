"""Generated from Smithy shape ``com.amazonaws.redshift#DescribeCustomDomainAssociationsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.custom_domain_certificate_arn_string
    import capo_redshift.types.custom_domain_name_string
    import capo_redshift.types.integer_optional
    import capo_redshift.types.string


class DescribeCustomDomainAssociationsMessage(TypedDict, closed=True):
    custom_domain_name: NotRequired[
        "capo_redshift.types.custom_domain_name_string.CustomDomainNameString"
    ]
    """<p>The custom domain name for the custom domain association.</p>"""
    custom_domain_certificate_arn: NotRequired[
        "capo_redshift.types.custom_domain_certificate_arn_string.CustomDomainCertificateArnString"
    ]
    """<p>The certificate Amazon Resource Name (ARN) for the custom domain association.</p>"""
    max_records: NotRequired["capo_redshift.types.integer_optional.IntegerOptional"]
    """<p>The maximum records setting for the associated custom domain.</p>"""
    marker: NotRequired["capo_redshift.types.string.String"]
    """<p>The marker for the custom domain association.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeCustomDomainAssociationsMessage,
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
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
