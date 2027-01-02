"""Generated from Smithy shape ``com.amazonaws.redshift#ModifyClusterSubnetGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string
    import capo_redshift.types.subnet_identifier_list


class ModifyClusterSubnetGroupMessage(TypedDict, closed=True):
    cluster_subnet_group_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the subnet group to be modified.</p>"""
    description: NotRequired["capo_redshift.types.string.String"]
    """<p>A text description of the subnet group to be modified.</p>"""
    subnet_ids: NotRequired[
        "capo_redshift.types.subnet_identifier_list.SubnetIdentifierList"
    ]
    """<p>An array of VPC subnet IDs. A maximum of 20 subnets can be modified in a single request.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyClusterSubnetGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cluster_subnet_group_name" in value:
        pairs.append(
            (
                f"{key_prefix}ClusterSubnetGroupName",
                str(value["cluster_subnet_group_name"]),
            )
        )
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "subnet_ids" in value:
        import capo_redshift.types.subnet_identifier_list

        capo_redshift.types.subnet_identifier_list._serialize_query(
            value["subnet_ids"], pairs, f"{key_prefix}SubnetIds"
        )
