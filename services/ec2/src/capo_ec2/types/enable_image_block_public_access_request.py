"""Generated from Smithy shape ``com.amazonaws.ec2#EnableImageBlockPublicAccessRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.image_block_public_access_enabled_state


class EnableImageBlockPublicAccessRequest(TypedDict, closed=True):
    image_block_public_access_state: NotRequired[
        "capo_ec2.types.image_block_public_access_enabled_state.ImageBlockPublicAccessEnabledState"
    ]
    """<p>Specify <code>block-new-sharing</code> to enable block public access for AMIs at the account level in the specified Region. This will block any attempt to publicly share your AMIs in the specified Region.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: EnableImageBlockPublicAccessRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "image_block_public_access_state" in value:
        import capo_ec2.types.image_block_public_access_enabled_state

        capo_ec2.types.image_block_public_access_enabled_state._serialize_ec2_query(
            value["image_block_public_access_state"],
            pairs,
            f"{key_prefix}ImageBlockPublicAccessState",
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
