"""Generated from Smithy shape ``com.amazonaws.acm#InventoryRelatedResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.inventory_association_status
    import capo_acm.types.inventory_related_resource_metadata
    import capo_acm.types.issuance_type
    import capo_acm.types.related_resource_type
    import capo_acm.types.resource_arn


class InventoryRelatedResource(TypedDict, closed=True):
    resource_type: "capo_acm.types.related_resource_type.RelatedResourceType"
    """The type of the resource."""
    resource_arn: "capo_acm.types.resource_arn.ResourceArn"
    """The resource's ARN."""
    issuance_type: NotRequired["capo_acm.types.issuance_type.IssuanceType"]
    """How AWS Certificate Manager holds the certificate. Present only for ACM_CERTIFICATE."""
    association_status: NotRequired[
        "capo_acm.types.inventory_association_status.InventoryAssociationStatus"
    ]
    """Whether the ACM certificate still holds this certificate. Present only for ACM_CERTIFICATE."""
    metadata: NotRequired[
        "capo_acm.types.inventory_related_resource_metadata.InventoryRelatedResourceMetadata"
    ]
    """What AWS Certificate Manager (ACM) or AWS Private Certificate Authority (AWS Private CA) reported for the resource named by ResourceArn, when the inventory last read it. The metadata's UpdatedAt says when. It describes that resource, not necessarily this certificate. After a renewal or reimport (AssociationStatus REPLACED), an ACM certificate's metadata describes the certificate it holds now. It is a stored copy, not a live read, and can be as old as the inventory's last read of the resource. Before you act on it, read ACM or AWS Private CA in the owning account. Absent when the inventory holds no read of the resource. Always absent for PCA_CERTIFICATE."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryRelatedResource) -> dict:
    out: dict = {}
    import capo_acm.types.related_resource_type

    out["ResourceType"] = capo_acm.types.related_resource_type.serialize_aws_json_1_1(
        value["resource_type"]
    )
    out["ResourceArn"] = value["resource_arn"]
    if "issuance_type" in value:
        import capo_acm.types.issuance_type

        out["IssuanceType"] = capo_acm.types.issuance_type.serialize_aws_json_1_1(
            value["issuance_type"]
        )
    if "association_status" in value:
        import capo_acm.types.inventory_association_status

        out["AssociationStatus"] = (
            capo_acm.types.inventory_association_status.serialize_aws_json_1_1(
                value["association_status"]
            )
        )
    if "metadata" in value:
        import capo_acm.types.inventory_related_resource_metadata

        out["Metadata"] = (
            capo_acm.types.inventory_related_resource_metadata.serialize_aws_json_1_1(
                value["metadata"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryRelatedResource:
    out: InventoryRelatedResource = {}  # type: ignore[typeddict-item]
    if data.get("ResourceType") is not None:
        import capo_acm.types.related_resource_type

        out["resource_type"] = (
            capo_acm.types.related_resource_type.deserialize_aws_json_1_1(
                data["ResourceType"]
            )
        )
    else:
        import typing

        out["resource_type"] = typing.cast(
            "capo_acm.types.related_resource_type.RelatedResourceType", ""
        )
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("IssuanceType") is not None:
        import capo_acm.types.issuance_type

        out["issuance_type"] = capo_acm.types.issuance_type.deserialize_aws_json_1_1(
            data["IssuanceType"]
        )
    if data.get("AssociationStatus") is not None:
        import capo_acm.types.inventory_association_status

        out["association_status"] = (
            capo_acm.types.inventory_association_status.deserialize_aws_json_1_1(
                data["AssociationStatus"]
            )
        )
    if data.get("Metadata") is not None:
        import capo_acm.types.inventory_related_resource_metadata

        out["metadata"] = (
            capo_acm.types.inventory_related_resource_metadata.deserialize_aws_json_1_1(
                data["Metadata"]
            )
        )
    return out
