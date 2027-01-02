"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeFpgaImageAttributeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.fpga_image_attribute_name
    import capo_ec2.types.fpga_image_id


class DescribeFpgaImageAttributeRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    fpga_image_id: NotRequired["capo_ec2.types.fpga_image_id.FpgaImageId"]
    """<p>The ID of the AFI.</p>"""
    attribute: NotRequired[
        "capo_ec2.types.fpga_image_attribute_name.FpgaImageAttributeName"
    ]
    """<p>The AFI attribute.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeFpgaImageAttributeRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "fpga_image_id" in value:
        pairs.append((f"{key_prefix}FpgaImageId", str(value["fpga_image_id"])))
    if "attribute" in value:
        import capo_ec2.types.fpga_image_attribute_name

        capo_ec2.types.fpga_image_attribute_name._serialize_ec2_query(
            value["attribute"], pairs, f"{key_prefix}Attribute"
        )
