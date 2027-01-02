"""Generated from Smithy shape ``com.amazonaws.redshift#DeleteClusterSecurityGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class DeleteClusterSecurityGroupMessage(TypedDict, closed=True):
    cluster_security_group_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the cluster security group to be deleted.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteClusterSecurityGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cluster_security_group_name" in value:
        pairs.append(
            (
                f"{key_prefix}ClusterSecurityGroupName",
                str(value["cluster_security_group_name"]),
            )
        )
