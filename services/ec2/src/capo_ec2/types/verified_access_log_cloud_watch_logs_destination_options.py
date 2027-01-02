"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessLogCloudWatchLogsDestinationOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string


class VerifiedAccessLogCloudWatchLogsDestinationOptions(TypedDict, closed=True):
    enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether logging is enabled.</p>"""
    log_group: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the CloudWatch Logs log group.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VerifiedAccessLogCloudWatchLogsDestinationOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "enabled" in value:
        pairs.append((f"{key_prefix}Enabled", "true" if value["enabled"] else "false"))
    if "log_group" in value:
        pairs.append((f"{key_prefix}LogGroup", str(value["log_group"])))
