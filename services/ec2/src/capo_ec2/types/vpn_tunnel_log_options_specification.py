"""Generated from Smithy shape ``com.amazonaws.ec2#VpnTunnelLogOptionsSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.cloud_watch_log_options_specification


class VpnTunnelLogOptionsSpecification(TypedDict, closed=True):
    cloud_watch_log_options: NotRequired[
        "capo_ec2.types.cloud_watch_log_options_specification.CloudWatchLogOptionsSpecification"
    ]
    """<p>Options for sending VPN tunnel logs to CloudWatch.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VpnTunnelLogOptionsSpecification, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cloud_watch_log_options" in value:
        import capo_ec2.types.cloud_watch_log_options_specification

        capo_ec2.types.cloud_watch_log_options_specification._serialize_ec2_query(
            value["cloud_watch_log_options"], pairs, f"{key_prefix}CloudWatchLogOptions"
        )
