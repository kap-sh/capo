"""Generated from Smithy shape ``com.amazonaws.ec2#FpgaImage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.date_time
    import capo_ec2.types.fpga_image_state
    import capo_ec2.types.instance_types_list
    import capo_ec2.types.pci_id
    import capo_ec2.types.product_code_list
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class FpgaImage(TypedDict, closed=True):
    fpga_image_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The FPGA image identifier (AFI ID).</p>"""
    fpga_image_global_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The global FPGA image identifier (AGFI ID).</p>"""
    name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the AFI.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>The description of the AFI.</p>"""
    shell_version: NotRequired["capo_ec2.types.string.String"]
    """<p>The version of the Amazon Web Services Shell that was used to create the bitstream.</p>"""
    pci_id: NotRequired["capo_ec2.types.pci_id.PciId"]
    """<p>Information about the PCI bus.</p>"""
    state: NotRequired["capo_ec2.types.fpga_image_state.FpgaImageState"]
    """<p>Information about the state of the AFI.</p>"""
    create_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The date and time the AFI was created.</p>"""
    update_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The time of the most recent update to the AFI.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the AFI.</p>"""
    owner_alias: NotRequired["capo_ec2.types.string.String"]
    """<p>The alias of the AFI owner. Possible values include <code>self</code>, <code>amazon</code>, and <code>aws-marketplace</code>.</p>"""
    product_codes: NotRequired["capo_ec2.types.product_code_list.ProductCodeList"]
    """<p>The product codes for the AFI.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Any tags assigned to the AFI.</p>"""
    public: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the AFI is public.</p>"""
    data_retention_support: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether data retention support is enabled for the AFI.</p>"""
    instance_types: NotRequired["capo_ec2.types.instance_types_list.InstanceTypesList"]
    """<p>The instance types supported by the AFI.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> FpgaImage:
    out: FpgaImage = {}  # type: ignore[typeddict-item]
    child_fpga_image_id = el.find("fpgaImageId")
    if child_fpga_image_id is not None:
        out["fpga_image_id"] = str(child_fpga_image_id.text or "")
    child_fpga_image_global_id = el.find("fpgaImageGlobalId")
    if child_fpga_image_global_id is not None:
        out["fpga_image_global_id"] = str(child_fpga_image_global_id.text or "")
    child_name = el.find("name")
    if child_name is not None:
        out["name"] = str(child_name.text or "")
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_shell_version = el.find("shellVersion")
    if child_shell_version is not None:
        out["shell_version"] = str(child_shell_version.text or "")
    child_pci_id = el.find("pciId")
    if child_pci_id is not None:
        import capo_ec2.types.pci_id

        out["pci_id"] = capo_ec2.types.pci_id._deserialize_ec2_query(child_pci_id)
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.fpga_image_state

        out["state"] = capo_ec2.types.fpga_image_state._deserialize_ec2_query(
            child_state
        )
    child_create_time = el.find("createTime")
    if child_create_time is not None:
        import capo_ec2.types.date_time

        out["create_time"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_create_time
        )
    child_update_time = el.find("updateTime")
    if child_update_time is not None:
        import capo_ec2.types.date_time

        out["update_time"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_update_time
        )
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_owner_alias = el.find("ownerAlias")
    if child_owner_alias is not None:
        out["owner_alias"] = str(child_owner_alias.text or "")
    child_product_codes = el.find("productCodes")
    if child_product_codes is not None:
        import capo_ec2.types.product_code_list

        out["product_codes"] = capo_ec2.types.product_code_list._deserialize_ec2_query(
            child_product_codes
        )
    child_tags = el.find("tags")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_public = el.find("public")
    if child_public is not None:
        out["public"] = (child_public.text or "").lower() == "true"
    child_data_retention_support = el.find("dataRetentionSupport")
    if child_data_retention_support is not None:
        out["data_retention_support"] = (
            child_data_retention_support.text or ""
        ).lower() == "true"
    child_instance_types = el.find("instanceTypes")
    if child_instance_types is not None:
        import capo_ec2.types.instance_types_list

        out["instance_types"] = (
            capo_ec2.types.instance_types_list._deserialize_ec2_query(
                child_instance_types
            )
        )
    return out
