"""Generated from Smithy shape ``com.amazonaws.batch#EksPodProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.boolean
    import capo_batch.types.eks_containers
    import capo_batch.types.eks_metadata
    import capo_batch.types.eks_pod_security_context
    import capo_batch.types.eks_volumes
    import capo_batch.types.image_pull_secrets
    import capo_batch.types.string


class EksPodProperties(TypedDict, closed=True):
    service_account_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the service account that's used to run the pod. For more information, see <a href="https://docs.aws.amazon.com/eks/latest/userguide/service-accounts.html">Kubernetes service accounts</a> and <a href="https://docs.aws.amazon.com/eks/latest/userguide/associate-service-account-role.html">Configure a Kubernetes service account to assume an IAM role</a> in the <i>Amazon EKS User Guide</i> and <a href="https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/">Configure service accounts for pods</a> in the <i>Kubernetes documentation</i>.</p>"""
    host_network: NotRequired["capo_batch.types.boolean.Boolean"]
    """<p>Indicates if the pod uses the hosts' network IP address. The default value is <code>true</code>. Setting this to <code>false</code> enables the Kubernetes pod networking model. Most Batch workloads are egress-only and don't require the overhead of IP allocation for each pod for incoming connections. For more information, see <a href="https://kubernetes.io/docs/concepts/security/pod-security-policy/#host-namespaces">Host namespaces</a> and <a href="https://kubernetes.io/docs/concepts/workloads/pods/#pod-networking">Pod networking</a> in the <i>Kubernetes documentation</i>.</p>"""
    dns_policy: NotRequired["capo_batch.types.string.String"]
    """<p>The DNS policy for the pod. The default value is <code>ClusterFirst</code>. If the <code>hostNetwork</code> parameter is not specified, the default is <code>ClusterFirstWithHostNet</code>. <code>ClusterFirst</code> indicates that any DNS query that does not match the configured cluster domain suffix is forwarded to the upstream nameserver inherited from the node. For more information, see <a href="https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/#pod-s-dns-policy">Pod's DNS policy</a> in the <i>Kubernetes documentation</i>.</p> <p>Valid values: <code>Default</code> | <code>ClusterFirst</code> | <code>ClusterFirstWithHostNet</code> </p>"""
    image_pull_secrets: NotRequired[
        "capo_batch.types.image_pull_secrets.ImagePullSecrets"
    ]
    """<p>References a Kubernetes secret resource. It holds a list of secrets. These secrets help to gain access to pull an images from a private registry.</p> <p> <code>ImagePullSecret$name</code> is required when this object is used.</p>"""
    containers: NotRequired["capo_batch.types.eks_containers.EksContainers"]
    """<p>The properties of the container that's used on the Amazon EKS pod.</p> <note> <p>This object is limited to 10 elements.</p> </note>"""
    init_containers: NotRequired["capo_batch.types.eks_containers.EksContainers"]
    """<p>These containers run before application containers, always runs to completion, and must complete successfully before the next container starts. These containers are registered with the Amazon EKS Connector agent and persists the registration information in the Kubernetes backend data store. For more information, see <a href="https://kubernetes.io/docs/concepts/workloads/pods/init-containers/">Init Containers</a> in the <i>Kubernetes documentation</i>.</p> <note> <p>This object is limited to 10 elements.</p> </note>"""
    volumes: NotRequired["capo_batch.types.eks_volumes.EksVolumes"]
    """<p>Specifies the volumes for a job definition that uses Amazon EKS resources.</p>"""
    metadata: NotRequired["capo_batch.types.eks_metadata.EksMetadata"]
    """<p>Metadata about the Kubernetes pod. For more information, see <a href="https://kubernetes.io/docs/concepts/overview/working-with-objects/kubernetes-objects/">Understanding Kubernetes Objects</a> in the <i>Kubernetes documentation</i>.</p>"""
    share_process_namespace: NotRequired["capo_batch.types.boolean.Boolean"]
    """<p>Indicates if the processes in a container are shared, or visible, to other containers in the same pod. For more information, see <a href="https://kubernetes.io/docs/tasks/configure-pod-container/share-process-namespace/">Share Process Namespace between Containers in a Pod</a>.</p>"""
    security_context: NotRequired[
        "capo_batch.types.eks_pod_security_context.EksPodSecurityContext"
    ]
    """<p>The security context to apply to the pod. The settings apply to all containers in the pod unless an individual container specifies an overriding value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EksPodProperties) -> dict:
    out: dict = {}
    if "service_account_name" in value:
        out["serviceAccountName"] = value["service_account_name"]
    if "host_network" in value:
        out["hostNetwork"] = value["host_network"]
    if "dns_policy" in value:
        out["dnsPolicy"] = value["dns_policy"]
    if "image_pull_secrets" in value:
        import capo_batch.types.image_pull_secrets

        out["imagePullSecrets"] = capo_batch.types.image_pull_secrets._serialize_json(
            value["image_pull_secrets"]
        )
    if "containers" in value:
        import capo_batch.types.eks_containers

        out["containers"] = capo_batch.types.eks_containers._serialize_json(
            value["containers"]
        )
    if "init_containers" in value:
        import capo_batch.types.eks_containers

        out["initContainers"] = capo_batch.types.eks_containers._serialize_json(
            value["init_containers"]
        )
    if "volumes" in value:
        import capo_batch.types.eks_volumes

        out["volumes"] = capo_batch.types.eks_volumes._serialize_json(value["volumes"])
    if "metadata" in value:
        import capo_batch.types.eks_metadata

        out["metadata"] = capo_batch.types.eks_metadata._serialize_json(
            value["metadata"]
        )
    if "share_process_namespace" in value:
        out["shareProcessNamespace"] = value["share_process_namespace"]
    if "security_context" in value:
        import capo_batch.types.eks_pod_security_context

        out["securityContext"] = (
            capo_batch.types.eks_pod_security_context._serialize_json(
                value["security_context"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EksPodProperties:
    out: EksPodProperties = {}  # type: ignore[typeddict-item]
    if data.get("serviceAccountName") is not None:
        out["service_account_name"] = data["serviceAccountName"]
    if data.get("hostNetwork") is not None:
        out["host_network"] = data["hostNetwork"]
    if data.get("dnsPolicy") is not None:
        out["dns_policy"] = data["dnsPolicy"]
    if data.get("imagePullSecrets") is not None:
        import capo_batch.types.image_pull_secrets

        out["image_pull_secrets"] = (
            capo_batch.types.image_pull_secrets._deserialize_json(
                data["imagePullSecrets"]
            )
        )
    if data.get("containers") is not None:
        import capo_batch.types.eks_containers

        out["containers"] = capo_batch.types.eks_containers._deserialize_json(
            data["containers"]
        )
    if data.get("initContainers") is not None:
        import capo_batch.types.eks_containers

        out["init_containers"] = capo_batch.types.eks_containers._deserialize_json(
            data["initContainers"]
        )
    if data.get("volumes") is not None:
        import capo_batch.types.eks_volumes

        out["volumes"] = capo_batch.types.eks_volumes._deserialize_json(data["volumes"])
    if data.get("metadata") is not None:
        import capo_batch.types.eks_metadata

        out["metadata"] = capo_batch.types.eks_metadata._deserialize_json(
            data["metadata"]
        )
    if data.get("shareProcessNamespace") is not None:
        out["share_process_namespace"] = data["shareProcessNamespace"]
    if data.get("securityContext") is not None:
        import capo_batch.types.eks_pod_security_context

        out["security_context"] = (
            capo_batch.types.eks_pod_security_context._deserialize_json(
                data["securityContext"]
            )
        )
    return out
