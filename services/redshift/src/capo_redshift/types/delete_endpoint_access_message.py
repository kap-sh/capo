"""Generated from Smithy shape ``com.amazonaws.redshift#DeleteEndpointAccessMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class DeleteEndpointAccessMessage(TypedDict, closed=True):
    endpoint_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The Redshift-managed VPC endpoint to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteEndpointAccessMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "endpoint_name" in value:
        pairs.append((f"{key_prefix}EndpointName", str(value["endpoint_name"])))
