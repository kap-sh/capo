"""Generated from Smithy shape ``com.amazonaws.resiliencehub#EksSource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.arn
    import capo_resiliencehub.types.eks_namespace_list


class EksSource(TypedDict, closed=True):
    eks_cluster_arn: "capo_resiliencehub.types.arn.Arn"
    """<p>Amazon Resource Name (ARN) of the Amazon Elastic Kubernetes Service cluster. The format for this ARN is: arn:<code>aws</code>:eks:<code>region</code>:<code>account-id</code>:cluster/<code>cluster-name</code>. For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html"> Amazon Resource Names (ARNs)</a> in the <i>Amazon Web Services General Reference</i> guide.</p>"""
    namespaces: "capo_resiliencehub.types.eks_namespace_list.EksNamespaceList"
    """<p>The list of namespaces located on your Amazon Elastic Kubernetes Service cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EksSource) -> dict:
    out: dict = {}
    out["eksClusterArn"] = value["eks_cluster_arn"]
    import capo_resiliencehub.types.eks_namespace_list

    out["namespaces"] = capo_resiliencehub.types.eks_namespace_list._serialize_json(
        value["namespaces"]
    )
    return out


def _deserialize_json(data: dict) -> EksSource:
    out: EksSource = {}  # type: ignore[typeddict-item]
    if data.get("eksClusterArn") is not None:
        out["eks_cluster_arn"] = data["eksClusterArn"]
    else:
        out["eks_cluster_arn"] = ""
    if data.get("namespaces") is not None:
        import capo_resiliencehub.types.eks_namespace_list

        out["namespaces"] = (
            capo_resiliencehub.types.eks_namespace_list._deserialize_json(
                data["namespaces"]
            )
        )
    else:
        out["namespaces"] = []
    return out
