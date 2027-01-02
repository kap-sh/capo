"""Generated from Smithy shape ``com.amazonaws.ec2#CreateFpgaImageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.storage_location
    import capo_ec2.types.string
    import capo_ec2.types.tag_specification_list


class CreateFpgaImageRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    input_storage_location: NotRequired[
        "capo_ec2.types.storage_location.StorageLocation"
    ]
    """<p>The location of the encrypted design checkpoint in Amazon S3. The input must be a tarball.</p>"""
    logs_storage_location: NotRequired[
        "capo_ec2.types.storage_location.StorageLocation"
    ]
    """<p>The location in Amazon S3 for the output logs.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>A description for the AFI.</p>"""
    name: NotRequired["capo_ec2.types.string.String"]
    """<p>A name for the AFI.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see <a href="https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html">Ensuring Idempotency</a>.</p>"""
    tag_specifications: NotRequired[
        "capo_ec2.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>The tags to apply to the FPGA image during creation.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateFpgaImageRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "input_storage_location" in value:
        import capo_ec2.types.storage_location

        capo_ec2.types.storage_location._serialize_ec2_query(
            value["input_storage_location"], pairs, f"{key_prefix}InputStorageLocation"
        )
    if "logs_storage_location" in value:
        import capo_ec2.types.storage_location

        capo_ec2.types.storage_location._serialize_ec2_query(
            value["logs_storage_location"], pairs, f"{key_prefix}LogsStorageLocation"
        )
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "name" in value:
        pairs.append((f"{key_prefix}Name", str(value["name"])))
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "tag_specifications" in value:
        import capo_ec2.types.tag_specification_list

        capo_ec2.types.tag_specification_list._serialize_ec2_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecification"
        )
