"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#DescribeNamespaceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.arn
    import capo_iotthingsgraph.types.namespace_name
    import capo_iotthingsgraph.types.version


class DescribeNamespaceResponse(TypedDict, closed=True):
    namespace_arn: NotRequired["capo_iotthingsgraph.types.arn.Arn"]
    """<p>The ARN of the namespace.</p>"""
    namespace_name: NotRequired[
        "capo_iotthingsgraph.types.namespace_name.NamespaceName"
    ]
    """<p>The name of the namespace.</p>"""
    tracking_namespace_name: NotRequired[
        "capo_iotthingsgraph.types.namespace_name.NamespaceName"
    ]
    """<p>The name of the public namespace that the latest namespace version is tracking.</p>"""
    tracking_namespace_version: NotRequired["capo_iotthingsgraph.types.version.Version"]
    """<p>The version of the public namespace that the latest version is tracking.</p>"""
    namespace_version: NotRequired["capo_iotthingsgraph.types.version.Version"]
    """<p>The version of the user's namespace to describe.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeNamespaceResponse:
    out: DescribeNamespaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("namespaceArn") is not None:
        out["namespace_arn"] = data["namespaceArn"]
    if data.get("namespaceName") is not None:
        out["namespace_name"] = data["namespaceName"]
    if data.get("trackingNamespaceName") is not None:
        out["tracking_namespace_name"] = data["trackingNamespaceName"]
    if data.get("trackingNamespaceVersion") is not None:
        out["tracking_namespace_version"] = data["trackingNamespaceVersion"]
    if data.get("namespaceVersion") is not None:
        out["namespace_version"] = data["namespaceVersion"]
    return out
