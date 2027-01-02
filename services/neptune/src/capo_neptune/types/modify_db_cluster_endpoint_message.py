"""Generated from Smithy shape ``com.amazonaws.neptune#ModifyDBClusterEndpointMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.string
    import capo_neptune.types.string_list


class ModifyDBClusterEndpointMessage(TypedDict, closed=True):
    db_cluster_endpoint_identifier: NotRequired["capo_neptune.types.string.String"]
    """<p>The identifier of the endpoint to modify. This parameter is stored as a lowercase string.</p>"""
    endpoint_type: NotRequired["capo_neptune.types.string.String"]
    """<p>The type of the endpoint. One of: <code>READER</code>, <code>WRITER</code>, <code>ANY</code>.</p>"""
    static_members: NotRequired["capo_neptune.types.string_list.StringList"]
    """<p>List of DB instance identifiers that are part of the custom endpoint group.</p>"""
    excluded_members: NotRequired["capo_neptune.types.string_list.StringList"]
    """<p>List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are reachable through the custom endpoint. Only relevant if the list of static members is empty.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyDBClusterEndpointMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_cluster_endpoint_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterEndpointIdentifier",
                str(value["db_cluster_endpoint_identifier"]),
            )
        )
    if "endpoint_type" in value:
        pairs.append((f"{key_prefix}EndpointType", str(value["endpoint_type"])))
    if "static_members" in value:
        import capo_neptune.types.string_list

        capo_neptune.types.string_list._serialize_query(
            value["static_members"], pairs, f"{key_prefix}StaticMembers"
        )
    if "excluded_members" in value:
        import capo_neptune.types.string_list

        capo_neptune.types.string_list._serialize_query(
            value["excluded_members"], pairs, f"{key_prefix}ExcludedMembers"
        )
