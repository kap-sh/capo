"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#DescribeControlPanelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.__string


class DescribeControlPanelRequest(TypedDict, closed=True):
    control_panel_arn: "capo_route53_recovery_control_config.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the control panel.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeControlPanelRequest) -> dict:
    out: dict = {}
    return out
