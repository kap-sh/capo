"""Generated from Smithy shape ``com.amazonaws.ec2#CancelSpotInstanceRequestsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.spot_instance_request_id_list


class CancelSpotInstanceRequestsRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    spot_instance_request_ids: NotRequired[
        "capo_ec2.types.spot_instance_request_id_list.SpotInstanceRequestIdList"
    ]
    """<p>The IDs of the Spot Instance requests.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CancelSpotInstanceRequestsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "spot_instance_request_ids" in value:
        import capo_ec2.types.spot_instance_request_id_list

        capo_ec2.types.spot_instance_request_id_list._serialize_ec2_query(
            value["spot_instance_request_ids"],
            pairs,
            f"{key_prefix}SpotInstanceRequestId",
        )
