"""Generated from Smithy shape ``com.amazonaws.iotsecuretunneling#TunnelSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsecuretunneling.types.date_type
    import capo_iotsecuretunneling.types.description
    import capo_iotsecuretunneling.types.tunnel_arn
    import capo_iotsecuretunneling.types.tunnel_id
    import capo_iotsecuretunneling.types.tunnel_status


class TunnelSummary(TypedDict, closed=True):
    tunnel_id: NotRequired["capo_iotsecuretunneling.types.tunnel_id.TunnelId"]
    """<p>The unique alpha-numeric identifier for the tunnel.</p>"""
    tunnel_arn: NotRequired["capo_iotsecuretunneling.types.tunnel_arn.TunnelArn"]
    """<p>The Amazon Resource Name of the tunnel. </p>"""
    status: NotRequired["capo_iotsecuretunneling.types.tunnel_status.TunnelStatus"]
    """<p>The status of a tunnel. Valid values are: Open and Closed.</p>"""
    description: NotRequired["capo_iotsecuretunneling.types.description.Description"]
    """<p>A description of the tunnel.</p>"""
    created_at: NotRequired["capo_iotsecuretunneling.types.date_type.DateType"]
    """<p>The time the tunnel was created.</p>"""
    last_updated_at: NotRequired["capo_iotsecuretunneling.types.date_type.DateType"]
    """<p>The time the tunnel was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TunnelSummary:
    out: TunnelSummary = {}  # type: ignore[typeddict-item]
    if data.get("tunnelId") is not None:
        out["tunnel_id"] = data["tunnelId"]
    if data.get("tunnelArn") is not None:
        out["tunnel_arn"] = data["tunnelArn"]
    if data.get("status") is not None:
        import capo_iotsecuretunneling.types.tunnel_status

        out["status"] = (
            capo_iotsecuretunneling.types.tunnel_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("createdAt") is not None:
        import capo_iotsecuretunneling.types.date_type

        out["created_at"] = (
            capo_iotsecuretunneling.types.date_type._deserialize_aws_json_1_1(
                data["createdAt"]
            )
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_iotsecuretunneling.types.date_type

        out["last_updated_at"] = (
            capo_iotsecuretunneling.types.date_type._deserialize_aws_json_1_1(
                data["lastUpdatedAt"]
            )
        )
    return out
