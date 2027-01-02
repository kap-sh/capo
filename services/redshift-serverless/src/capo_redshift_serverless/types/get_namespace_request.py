"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#GetNamespaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.namespace_name


class GetNamespaceRequest(TypedDict, closed=True):
    namespace_name: "capo_redshift_serverless.types.namespace_name.NamespaceName"
    """<p>The name of the namespace to retrieve information for.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetNamespaceRequest) -> dict:
    out: dict = {}
    out["namespaceName"] = value["namespace_name"]
    return out
