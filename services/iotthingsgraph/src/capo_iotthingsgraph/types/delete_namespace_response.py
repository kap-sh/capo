"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#DeleteNamespaceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.arn
    import capo_iotthingsgraph.types.namespace_name


class DeleteNamespaceResponse(TypedDict, closed=True):
    namespace_arn: NotRequired["capo_iotthingsgraph.types.arn.Arn"]
    """<p>The ARN of the namespace to be deleted.</p>"""
    namespace_name: NotRequired[
        "capo_iotthingsgraph.types.namespace_name.NamespaceName"
    ]
    """<p>The name of the namespace to be deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteNamespaceResponse:
    out: DeleteNamespaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("namespaceArn") is not None:
        out["namespace_arn"] = data["namespaceArn"]
    if data.get("namespaceName") is not None:
        out["namespace_name"] = data["namespaceName"]
    return out
