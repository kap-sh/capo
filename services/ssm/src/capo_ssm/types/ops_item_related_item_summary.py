"""Generated from Smithy shape ``com.amazonaws.ssm#OpsItemRelatedItemSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.date_time
    import capo_ssm.types.ops_item_id
    import capo_ssm.types.ops_item_identity
    import capo_ssm.types.ops_item_related_item_association_id
    import capo_ssm.types.ops_item_related_item_association_resource_type
    import capo_ssm.types.ops_item_related_item_association_resource_uri
    import capo_ssm.types.ops_item_related_item_association_type


class OpsItemRelatedItemSummary(TypedDict, closed=True):
    ops_item_id: NotRequired["capo_ssm.types.ops_item_id.OpsItemId"]
    """<p>The OpsItem ID.</p>"""
    association_id: NotRequired[
        "capo_ssm.types.ops_item_related_item_association_id.OpsItemRelatedItemAssociationId"
    ]
    """<p>The association ID.</p>"""
    resource_type: NotRequired[
        "capo_ssm.types.ops_item_related_item_association_resource_type.OpsItemRelatedItemAssociationResourceType"
    ]
    """<p>The resource type.</p>"""
    association_type: NotRequired[
        "capo_ssm.types.ops_item_related_item_association_type.OpsItemRelatedItemAssociationType"
    ]
    """<p>The association type.</p>"""
    resource_uri: NotRequired[
        "capo_ssm.types.ops_item_related_item_association_resource_uri.OpsItemRelatedItemAssociationResourceUri"
    ]
    """<p>The Amazon Resource Name (ARN) of the related-item resource.</p>"""
    created_by: NotRequired["capo_ssm.types.ops_item_identity.OpsItemIdentity"]
    created_time: NotRequired["capo_ssm.types.date_time.DateTime"]
    """<p>The time the related-item association was created.</p>"""
    last_modified_by: NotRequired["capo_ssm.types.ops_item_identity.OpsItemIdentity"]
    last_modified_time: NotRequired["capo_ssm.types.date_time.DateTime"]
    """<p>The time the related-item association was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OpsItemRelatedItemSummary:
    out: OpsItemRelatedItemSummary = {}  # type: ignore[typeddict-item]
    if data.get("OpsItemId") is not None:
        out["ops_item_id"] = data["OpsItemId"]
    if data.get("AssociationId") is not None:
        out["association_id"] = data["AssociationId"]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("AssociationType") is not None:
        out["association_type"] = data["AssociationType"]
    if data.get("ResourceUri") is not None:
        out["resource_uri"] = data["ResourceUri"]
    if data.get("CreatedBy") is not None:
        import capo_ssm.types.ops_item_identity

        out["created_by"] = capo_ssm.types.ops_item_identity._deserialize_aws_json_1_1(
            data["CreatedBy"]
        )
    if data.get("CreatedTime") is not None:
        import capo_ssm.types.date_time

        out["created_time"] = capo_ssm.types.date_time._deserialize_aws_json_1_1(
            data["CreatedTime"]
        )
    if data.get("LastModifiedBy") is not None:
        import capo_ssm.types.ops_item_identity

        out["last_modified_by"] = (
            capo_ssm.types.ops_item_identity._deserialize_aws_json_1_1(
                data["LastModifiedBy"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_ssm.types.date_time

        out["last_modified_time"] = capo_ssm.types.date_time._deserialize_aws_json_1_1(
            data["LastModifiedTime"]
        )
    return out
