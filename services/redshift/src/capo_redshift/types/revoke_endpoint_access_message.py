"""Generated from Smithy shape ``com.amazonaws.redshift#RevokeEndpointAccessMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.boolean
    import capo_redshift.types.string
    import capo_redshift.types.vpc_identifier_list


class RevokeEndpointAccessMessage(TypedDict, closed=True):
    cluster_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The cluster to revoke access from.</p>"""
    account: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Web Services account ID whose access is to be revoked.</p>"""
    vpc_ids: NotRequired["capo_redshift.types.vpc_identifier_list.VpcIdentifierList"]
    """<p>The virtual private cloud (VPC) identifiers for which access is to be revoked.</p>"""
    force: NotRequired["capo_redshift.types.boolean.Boolean"]
    """<p>Indicates whether to force the revoke action. If true, the Redshift-managed VPC endpoints associated with the endpoint authorization are also deleted.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RevokeEndpointAccessMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}ClusterIdentifier", str(value["cluster_identifier"]))
        )
    if "account" in value:
        pairs.append((f"{key_prefix}Account", str(value["account"])))
    if "vpc_ids" in value:
        import capo_redshift.types.vpc_identifier_list

        capo_redshift.types.vpc_identifier_list._serialize_query(
            value["vpc_ids"], pairs, f"{key_prefix}VpcIds"
        )
    if "force" in value:
        pairs.append((f"{key_prefix}Force", "true" if value["force"] else "false"))
