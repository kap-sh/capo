"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#DescribeControlPanelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.control_panel


class DescribeControlPanelResponse(TypedDict, closed=True):
    control_panel: NotRequired[
        "capo_route53_recovery_control_config.types.control_panel.ControlPanel"
    ]
    """<p>Information about the control panel.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeControlPanelResponse:
    out: DescribeControlPanelResponse = {}  # type: ignore[typeddict-item]
    if data.get("ControlPanel") is not None:
        import capo_route53_recovery_control_config.types.control_panel

        out["control_panel"] = (
            capo_route53_recovery_control_config.types.control_panel._deserialize_json(
                data["ControlPanel"]
            )
        )
    return out
