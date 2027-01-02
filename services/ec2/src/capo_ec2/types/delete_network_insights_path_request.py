"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteNetworkInsightsPathRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.network_insights_path_id


class DeleteNetworkInsightsPathRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    network_insights_path_id: NotRequired[
        "capo_ec2.types.network_insights_path_id.NetworkInsightsPathId"
    ]
    """<p>The ID of the path.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DeleteNetworkInsightsPathRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "network_insights_path_id" in value:
        pairs.append(
            (
                f"{key_prefix}NetworkInsightsPathId",
                str(value["network_insights_path_id"]),
            )
        )
