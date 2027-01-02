"""Generated from Smithy shape ``com.amazonaws.ec2#CopyFpgaImageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string


class CopyFpgaImageRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    source_fpga_image_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the source AFI.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>The description for the new AFI.</p>"""
    name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name for the new AFI. The default is the name of the source AFI.</p>"""
    source_region: NotRequired["capo_ec2.types.string.String"]
    """<p>The Region that contains the source AFI.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see <a href="https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html">Ensuring idempotency</a>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CopyFpgaImageRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "source_fpga_image_id" in value:
        pairs.append(
            (f"{key_prefix}SourceFpgaImageId", str(value["source_fpga_image_id"]))
        )
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "name" in value:
        pairs.append((f"{key_prefix}Name", str(value["name"])))
    if "source_region" in value:
        pairs.append((f"{key_prefix}SourceRegion", str(value["source_region"])))
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
