"""Generated from Smithy shape ``com.amazonaws.elasticache#ModifyCacheSubnetGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.string
    import capo_elasticache.types.subnet_identifier_list


class ModifyCacheSubnetGroupMessage(TypedDict, closed=True):
    cache_subnet_group_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name for the cache subnet group. This value is stored as a lowercase string.</p> <p>Constraints: Must contain no more than 255 alphanumeric characters or hyphens.</p> <p>Example: <code>mysubnetgroup</code> </p>"""
    cache_subnet_group_description: NotRequired["capo_elasticache.types.string.String"]
    """<p>A description of the cache subnet group.</p>"""
    subnet_ids: NotRequired[
        "capo_elasticache.types.subnet_identifier_list.SubnetIdentifierList"
    ]
    """<p>The EC2 subnet IDs for the cache subnet group.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyCacheSubnetGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cache_subnet_group_name" in value:
        pairs.append(
            (f"{key_prefix}CacheSubnetGroupName", str(value["cache_subnet_group_name"]))
        )
    if "cache_subnet_group_description" in value:
        pairs.append(
            (
                f"{key_prefix}CacheSubnetGroupDescription",
                str(value["cache_subnet_group_description"]),
            )
        )
    if "subnet_ids" in value:
        import capo_elasticache.types.subnet_identifier_list

        capo_elasticache.types.subnet_identifier_list._serialize_query(
            value["subnet_ids"], pairs, f"{key_prefix}SubnetIds"
        )
