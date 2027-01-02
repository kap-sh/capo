"""Generated from Smithy shape ``com.amazonaws.neptune#DeleteDBClusterEndpointMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.string


class DeleteDBClusterEndpointMessage(TypedDict, closed=True):
    db_cluster_endpoint_identifier: NotRequired["capo_neptune.types.string.String"]
    """<p>The identifier associated with the custom endpoint. This parameter is stored as a lowercase string.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteDBClusterEndpointMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_cluster_endpoint_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterEndpointIdentifier",
                str(value["db_cluster_endpoint_identifier"]),
            )
        )
