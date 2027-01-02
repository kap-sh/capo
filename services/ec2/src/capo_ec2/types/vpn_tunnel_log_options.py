"""Generated from Smithy shape ``com.amazonaws.ec2#VpnTunnelLogOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.cloud_watch_log_options


class VpnTunnelLogOptions(TypedDict, closed=True):
    cloud_watch_log_options: NotRequired[
        "capo_ec2.types.cloud_watch_log_options.CloudWatchLogOptions"
    ]
    """<p>Options for sending VPN tunnel logs to CloudWatch.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpnTunnelLogOptions:
    out: VpnTunnelLogOptions = {}  # type: ignore[typeddict-item]
    child_cloud_watch_log_options = el.find("cloudWatchLogOptions")
    if child_cloud_watch_log_options is not None:
        import capo_ec2.types.cloud_watch_log_options

        out["cloud_watch_log_options"] = (
            capo_ec2.types.cloud_watch_log_options._deserialize_ec2_query(
                child_cloud_watch_log_options
            )
        )
    return out
