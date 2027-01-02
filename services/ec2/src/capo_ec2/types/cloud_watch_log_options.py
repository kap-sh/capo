"""Generated from Smithy shape ``com.amazonaws.ec2#CloudWatchLogOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string


class CloudWatchLogOptions(TypedDict, closed=True):
    log_enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Status of VPN tunnel logging feature. Default value is <code>False</code>.</p> <p>Valid values: <code>True</code> | <code>False</code> </p>"""
    log_group_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the CloudWatch log group to send logs to.</p>"""
    log_output_format: NotRequired["capo_ec2.types.string.String"]
    """<p>Configured log format. Default format is <code>json</code>.</p> <p>Valid values: <code>json</code> | <code>text</code> </p>"""
    bgp_log_enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether Border Gateway Protocol (BGP) logging is enabled for the VPN connection. Default value is <code>False</code>.</p> <p>Valid values: <code>True</code> | <code>False</code> </p>"""
    bgp_log_group_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the CloudWatch log group for BGP logs.</p>"""
    bgp_log_output_format: NotRequired["capo_ec2.types.string.String"]
    """<p>The output format for BGP logs sent to CloudWatch. Default format is <code>json</code>.</p> <p>Valid values: <code>json</code> | <code>text</code> </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CloudWatchLogOptions:
    out: CloudWatchLogOptions = {}  # type: ignore[typeddict-item]
    child_log_enabled = el.find("logEnabled")
    if child_log_enabled is not None:
        out["log_enabled"] = (child_log_enabled.text or "").lower() == "true"
    child_log_group_arn = el.find("logGroupArn")
    if child_log_group_arn is not None:
        out["log_group_arn"] = str(child_log_group_arn.text or "")
    child_log_output_format = el.find("logOutputFormat")
    if child_log_output_format is not None:
        out["log_output_format"] = str(child_log_output_format.text or "")
    child_bgp_log_enabled = el.find("bgpLogEnabled")
    if child_bgp_log_enabled is not None:
        out["bgp_log_enabled"] = (child_bgp_log_enabled.text or "").lower() == "true"
    child_bgp_log_group_arn = el.find("bgpLogGroupArn")
    if child_bgp_log_group_arn is not None:
        out["bgp_log_group_arn"] = str(child_bgp_log_group_arn.text or "")
    child_bgp_log_output_format = el.find("bgpLogOutputFormat")
    if child_bgp_log_output_format is not None:
        out["bgp_log_output_format"] = str(child_bgp_log_output_format.text or "")
    return out
