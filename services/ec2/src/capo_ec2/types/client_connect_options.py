"""Generated from Smithy shape ``com.amazonaws.ec2#ClientConnectOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string


class ClientConnectOptions(TypedDict, closed=True):
    enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether client connect options are enabled. The default is <code>false</code> (not enabled).</p>"""
    lambda_function_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the Lambda function used for connection authorization.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ClientConnectOptions, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "enabled" in value:
        pairs.append((f"{key_prefix}Enabled", "true" if value["enabled"] else "false"))
    if "lambda_function_arn" in value:
        pairs.append(
            (f"{key_prefix}LambdaFunctionArn", str(value["lambda_function_arn"]))
        )
