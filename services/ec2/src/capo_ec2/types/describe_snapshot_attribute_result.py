"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeSnapshotAttributeResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.create_volume_permission_list
    import capo_ec2.types.product_code_list
    import capo_ec2.types.string


class DescribeSnapshotAttributeResult(TypedDict, closed=True):
    product_codes: NotRequired["capo_ec2.types.product_code_list.ProductCodeList"]
    """<p>The product codes.</p>"""
    snapshot_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the EBS snapshot.</p>"""
    create_volume_permissions: NotRequired[
        "capo_ec2.types.create_volume_permission_list.CreateVolumePermissionList"
    ]
    """<p>The users and groups that have the permissions for creating volumes from the snapshot.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeSnapshotAttributeResult:
    out: DescribeSnapshotAttributeResult = {}  # type: ignore[typeddict-item]
    child_product_codes = el.find("productCodes")
    if child_product_codes is not None:
        import capo_ec2.types.product_code_list

        out["product_codes"] = capo_ec2.types.product_code_list._deserialize_ec2_query(
            child_product_codes
        )
    child_snapshot_id = el.find("snapshotId")
    if child_snapshot_id is not None:
        out["snapshot_id"] = str(child_snapshot_id.text or "")
    child_create_volume_permissions = el.find("createVolumePermission")
    if child_create_volume_permissions is not None:
        import capo_ec2.types.create_volume_permission_list

        out["create_volume_permissions"] = (
            capo_ec2.types.create_volume_permission_list._deserialize_ec2_query(
                child_create_volume_permissions
            )
        )
    return out
