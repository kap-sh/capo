"""Generated from Smithy shape ``com.amazonaws.redshift#AuthorizeClusterSecurityGroupIngressResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.cluster_security_group


class AuthorizeClusterSecurityGroupIngressResult(TypedDict, closed=True):
    cluster_security_group: NotRequired[
        "capo_redshift.types.cluster_security_group.ClusterSecurityGroup"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AuthorizeClusterSecurityGroupIngressResult:
    out: AuthorizeClusterSecurityGroupIngressResult = {}  # type: ignore[typeddict-item]
    child_cluster_security_group = el.find("ClusterSecurityGroup")
    if child_cluster_security_group is not None:
        import capo_redshift.types.cluster_security_group

        out["cluster_security_group"] = (
            capo_redshift.types.cluster_security_group._deserialize_query(
                child_cluster_security_group
            )
        )
    return out
