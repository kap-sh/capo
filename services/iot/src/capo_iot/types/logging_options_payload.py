"""Generated from Smithy shape ``com.amazonaws.iot#LoggingOptionsPayload``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.aws_arn
    import capo_iot.types.log_level


class LoggingOptionsPayload(TypedDict, closed=True):
    role_arn: "capo_iot.types.aws_arn.AwsArn"
    """<p>The ARN of the IAM role that grants access.</p>"""
    log_level: NotRequired["capo_iot.types.log_level.LogLevel"]
    """<p>The log level.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LoggingOptionsPayload) -> dict:
    out: dict = {}
    out["roleArn"] = value["role_arn"]
    if "log_level" in value:
        import capo_iot.types.log_level

        out["logLevel"] = capo_iot.types.log_level._serialize_json(value["log_level"])
    return out
