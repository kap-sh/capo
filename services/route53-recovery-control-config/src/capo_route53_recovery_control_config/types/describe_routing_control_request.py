"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#DescribeRoutingControlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.__string


class DescribeRoutingControlRequest(TypedDict, closed=True):
    routing_control_arn: "capo_route53_recovery_control_config.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the routing control.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeRoutingControlRequest) -> dict:
    out: dict = {}
    return out
