"""Generated from Smithy shape ``com.amazonaws.redshift#DescribePartnersInputMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.partner_integration_account_id
    import capo_redshift.types.partner_integration_cluster_identifier
    import capo_redshift.types.partner_integration_database_name
    import capo_redshift.types.partner_integration_partner_name


class DescribePartnersInputMessage(TypedDict, closed=True):
    account_id: NotRequired[
        "capo_redshift.types.partner_integration_account_id.PartnerIntegrationAccountId"
    ]
    """<p>The Amazon Web Services account ID that owns the cluster.</p>"""
    cluster_identifier: NotRequired[
        "capo_redshift.types.partner_integration_cluster_identifier.PartnerIntegrationClusterIdentifier"
    ]
    """<p>The cluster identifier of the cluster whose partner integration is being described.</p>"""
    database_name: NotRequired[
        "capo_redshift.types.partner_integration_database_name.PartnerIntegrationDatabaseName"
    ]
    """<p>The name of the database whose partner integration is being described. If database name is not specified, then all databases in the cluster are described.</p>"""
    partner_name: NotRequired[
        "capo_redshift.types.partner_integration_partner_name.PartnerIntegrationPartnerName"
    ]
    """<p>The name of the partner that is being described. If partner name is not specified, then all partner integrations are described.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribePartnersInputMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "account_id" in value:
        pairs.append((f"{key_prefix}AccountId", str(value["account_id"])))
    if "cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}ClusterIdentifier", str(value["cluster_identifier"]))
        )
    if "database_name" in value:
        pairs.append((f"{key_prefix}DatabaseName", str(value["database_name"])))
    if "partner_name" in value:
        pairs.append((f"{key_prefix}PartnerName", str(value["partner_name"])))
