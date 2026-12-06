"""Generated from Smithy shape ``com.amazonaws.rds#MemberClusterProvisioningConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.boolean_optional
    import capo_rds.types.kms_key_id_or_arn
    import capo_rds.types.string
    import capo_rds.types.subnet_group_name
    import capo_rds.types.tag_list
    import capo_rds.types.tag_specification_list


class MemberClusterProvisioningConfiguration(TypedDict, closed=True):
    copy_tags_to_snapshot: NotRequired[
        "capo_rds.types.boolean_optional.BooleanOptional"
    ]
    """<p>Specifies whether to copy all tags from the DB cluster to snapshots of the DB cluster.</p> <p>Default: <code>false</code> </p>"""
    db_subnet_group_name: NotRequired[
        "capo_rds.types.subnet_group_name.SubnetGroupName"
    ]
    """<p>The name of the DB subnet group to use for the DB cluster.</p> <p>Constraints: If supplied, must match the name of an existing DB subnet group.</p> <p>Example: <code>mydbsubnetgroup</code> </p>"""
    deletion_protection: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Specifies whether the DB cluster has deletion protection enabled. The DB cluster can't be deleted when deletion protection is enabled.</p> <p>Default: <code>false</code> </p>"""
    engine_lifecycle_support: NotRequired["capo_rds.types.string.String"]
    """<p>The life cycle type for the DB cluster.</p> <p>Valid Values:</p> <ul> <li> <p> <code>open-source-rds-extended-support</code> - The DB cluster is enrolled in Amazon RDS Extended Support.</p> </li> <li> <p> <code>open-source-rds-extended-support-disabled</code> - The DB cluster isn't enrolled in Amazon RDS Extended Support.</p> </li> </ul> <p>Default: <code>open-source-rds-extended-support</code> </p>"""
    kms_key_id: NotRequired["capo_rds.types.kms_key_id_or_arn.KmsKeyIdOrArn"]
    """<p>The Amazon Web Services KMS key identifier to use to encrypt the DB cluster.</p> <p>Default: The KMS key that encrypts the source. For <code>RestoreDBClusterGroupFromSnapshot</code>, that's the key of the member DB cluster snapshot. For <code>RestoreDBClusterGroupToPointInTime</code>, it's the key of the source DB cluster.</p>"""
    tags: NotRequired["capo_rds.types.tag_list.TagList"]
    """<p>Tags to assign to the DB cluster.</p>"""
    tag_specifications: NotRequired[
        "capo_rds.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>Tags to assign to resources associated with the DB cluster.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: MemberClusterProvisioningConfiguration,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "copy_tags_to_snapshot" in value:
        pairs.append(
            (
                f"{key_prefix}CopyTagsToSnapshot",
                "true" if value["copy_tags_to_snapshot"] else "false",
            )
        )
    if "db_subnet_group_name" in value:
        pairs.append(
            (f"{key_prefix}DBSubnetGroupName", str(value["db_subnet_group_name"]))
        )
    if "deletion_protection" in value:
        pairs.append(
            (
                f"{key_prefix}DeletionProtection",
                "true" if value["deletion_protection"] else "false",
            )
        )
    if "engine_lifecycle_support" in value:
        pairs.append(
            (
                f"{key_prefix}EngineLifecycleSupport",
                str(value["engine_lifecycle_support"]),
            )
        )
    if "kms_key_id" in value:
        pairs.append((f"{key_prefix}KmsKeyId", str(value["kms_key_id"])))
    if "tags" in value:
        import capo_rds.types.tag_list

        capo_rds.types.tag_list.serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
    if "tag_specifications" in value:
        import capo_rds.types.tag_specification_list

        capo_rds.types.tag_specification_list.serialize_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecifications"
        )


def deserialize_query(el: Element) -> MemberClusterProvisioningConfiguration:
    out: MemberClusterProvisioningConfiguration = {}  # type: ignore[typeddict-item]
    child_copy_tags_to_snapshot = el.find("CopyTagsToSnapshot")
    if child_copy_tags_to_snapshot is not None:
        out["copy_tags_to_snapshot"] = (
            child_copy_tags_to_snapshot.text or ""
        ).lower() == "true"
    child_db_subnet_group_name = el.find("DBSubnetGroupName")
    if child_db_subnet_group_name is not None:
        out["db_subnet_group_name"] = str(child_db_subnet_group_name.text or "")
    child_deletion_protection = el.find("DeletionProtection")
    if child_deletion_protection is not None:
        out["deletion_protection"] = (
            child_deletion_protection.text or ""
        ).lower() == "true"
    child_engine_lifecycle_support = el.find("EngineLifecycleSupport")
    if child_engine_lifecycle_support is not None:
        out["engine_lifecycle_support"] = str(child_engine_lifecycle_support.text or "")
    child_kms_key_id = el.find("KmsKeyId")
    if child_kms_key_id is not None:
        out["kms_key_id"] = str(child_kms_key_id.text or "")
    child_tags = el.find("Tags")
    if child_tags is not None:
        import capo_rds.types.tag_list

        out["tags"] = capo_rds.types.tag_list.deserialize_query(child_tags)
    child_tag_specifications = el.find("TagSpecifications")
    if child_tag_specifications is not None:
        import capo_rds.types.tag_specification_list

        out["tag_specifications"] = (
            capo_rds.types.tag_specification_list.deserialize_query(
                child_tag_specifications
            )
        )
    return out
