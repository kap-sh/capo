"""Generated from Smithy shape ``com.amazonaws.cloudformation#LoggingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.log_group_name
    import capo_cloudformation.types.role_arn2


class LoggingConfig(TypedDict, closed=True):
    log_role_arn: NotRequired["capo_cloudformation.types.role_arn2.RoleARN2"]
    """<p>The Amazon Resource Name (ARN) of the role that CloudFormation should assume when sending log entries to CloudWatch Logs.</p>"""
    log_group_name: NotRequired["capo_cloudformation.types.log_group_name.LogGroupName"]
    """<p>The Amazon CloudWatch Logs group to which CloudFormation sends error logging information when invoking the extension's handlers.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: LoggingConfig, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "log_role_arn" in value:
        pairs.append((f"{key_prefix}LogRoleArn", str(value["log_role_arn"])))
    if "log_group_name" in value:
        pairs.append((f"{key_prefix}LogGroupName", str(value["log_group_name"])))


def _deserialize_query(el: Element) -> LoggingConfig:
    out: LoggingConfig = {}  # type: ignore[typeddict-item]
    child_log_role_arn = el.find("LogRoleArn")
    if child_log_role_arn is not None:
        out["log_role_arn"] = str(child_log_role_arn.text or "")
    child_log_group_name = el.find("LogGroupName")
    if child_log_group_name is not None:
        out["log_group_name"] = str(child_log_group_name.text or "")
    return out
