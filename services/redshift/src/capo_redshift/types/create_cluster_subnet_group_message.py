"""Generated from Smithy shape ``com.amazonaws.redshift#CreateClusterSubnetGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string
    import capo_redshift.types.subnet_identifier_list
    import capo_redshift.types.tag_list


class CreateClusterSubnetGroupMessage(TypedDict, closed=True):
    cluster_subnet_group_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name for the subnet group. Amazon Redshift stores the value as a lowercase string.</p> <p>Constraints:</p> <ul> <li> <p>Must contain no more than 255 alphanumeric characters or hyphens.</p> </li> <li> <p>Must not be "Default".</p> </li> <li> <p>Must be unique for all subnet groups that are created by your Amazon Web Services account.</p> </li> </ul> <p>Example: <code>examplesubnetgroup</code> </p>"""
    description: NotRequired["capo_redshift.types.string.String"]
    """<p>A description for the subnet group.</p>"""
    subnet_ids: NotRequired[
        "capo_redshift.types.subnet_identifier_list.SubnetIdentifierList"
    ]
    """<p>An array of VPC subnet IDs. A maximum of 20 subnets can be modified in a single request.</p>"""
    tags: NotRequired["capo_redshift.types.tag_list.TagList"]
    """<p>A list of tag instances.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateClusterSubnetGroupMessage, pairs: list[tuple[str, str]], prefix: str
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
    if "tags" in value:
        import capo_redshift.types.tag_list

        capo_redshift.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
