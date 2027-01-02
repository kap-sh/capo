"""Generated from Smithy shape ``com.amazonaws.ec2#FpgaImageAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.load_permission_list
    import capo_ec2.types.product_code_list
    import capo_ec2.types.string


class FpgaImageAttribute(TypedDict, closed=True):
    fpga_image_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the AFI.</p>"""
    name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the AFI.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>The description of the AFI.</p>"""
    load_permissions: NotRequired[
        "capo_ec2.types.load_permission_list.LoadPermissionList"
    ]
    """<p>The load permissions.</p>"""
    product_codes: NotRequired["capo_ec2.types.product_code_list.ProductCodeList"]
    """<p>The product codes.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> FpgaImageAttribute:
    out: FpgaImageAttribute = {}  # type: ignore[typeddict-item]
    child_fpga_image_id = el.find("fpgaImageId")
    if child_fpga_image_id is not None:
        out["fpga_image_id"] = str(child_fpga_image_id.text or "")
    child_name = el.find("name")
    if child_name is not None:
        out["name"] = str(child_name.text or "")
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_load_permissions = el.find("loadPermissions")
    if child_load_permissions is not None:
        import capo_ec2.types.load_permission_list

        out["load_permissions"] = (
            capo_ec2.types.load_permission_list._deserialize_ec2_query(
                child_load_permissions
            )
        )
    child_product_codes = el.find("productCodes")
    if child_product_codes is not None:
        import capo_ec2.types.product_code_list

        out["product_codes"] = capo_ec2.types.product_code_list._deserialize_ec2_query(
            child_product_codes
        )
    return out
