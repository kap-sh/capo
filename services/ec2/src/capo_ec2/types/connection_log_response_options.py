"""Generated from Smithy shape ``com.amazonaws.ec2#ConnectionLogResponseOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string


class ConnectionLogResponseOptions(TypedDict, closed=True):
    enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether client connection logging is enabled for the Client VPN endpoint.</p>"""
    cloudwatch_log_group: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the Amazon CloudWatch Logs log group to which connection logging data is published.</p>"""
    cloudwatch_log_stream: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the Amazon CloudWatch Logs log stream to which connection logging data is published.</p>"""
    include_authorization_policy_context: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Specifies whether the authorization policy evaluation context is included in the connection logs for the Client VPN endpoint.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ConnectionLogResponseOptions:
    out: ConnectionLogResponseOptions = {}  # type: ignore[typeddict-item]
    child_enabled = el.find("Enabled")
    if child_enabled is not None:
        out["enabled"] = (child_enabled.text or "").lower() == "true"
    child_cloudwatch_log_group = el.find("CloudwatchLogGroup")
    if child_cloudwatch_log_group is not None:
        out["cloudwatch_log_group"] = str(child_cloudwatch_log_group.text or "")
    child_cloudwatch_log_stream = el.find("CloudwatchLogStream")
    if child_cloudwatch_log_stream is not None:
        out["cloudwatch_log_stream"] = str(child_cloudwatch_log_stream.text or "")
    child_include_authorization_policy_context = el.find(
        "IncludeAuthorizationPolicyContext"
    )
    if child_include_authorization_policy_context is not None:
        out["include_authorization_policy_context"] = (
            child_include_authorization_policy_context.text or ""
        ).lower() == "true"
    return out
