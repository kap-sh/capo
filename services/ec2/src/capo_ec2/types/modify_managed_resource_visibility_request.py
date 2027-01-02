"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyManagedResourceVisibilityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.managed_resource_default_visibility


class ModifyManagedResourceVisibilityRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    default_visibility: NotRequired[
        "capo_ec2.types.managed_resource_default_visibility.ManagedResourceDefaultVisibility"
    ]
    """<p>The default visibility setting for managed resources. Valid values: <code>hidden</code> | <code>visible</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyManagedResourceVisibilityRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "default_visibility" in value:
        import capo_ec2.types.managed_resource_default_visibility

        capo_ec2.types.managed_resource_default_visibility._serialize_ec2_query(
            value["default_visibility"], pairs, f"{key_prefix}DefaultVisibility"
        )
