"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#ListControlPanelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.__list_of_control_panel
    import capo_route53_recovery_control_config.types.__string_min1_max8096_pattern_s


class ListControlPanelsResponse(TypedDict, closed=True):
    control_panels: NotRequired[
        "capo_route53_recovery_control_config.types.__list_of_control_panel.__listOfControlPanel"
    ]
    """<p>The result of a successful ListControlPanel request.</p>"""
    next_token: NotRequired[
        "capo_route53_recovery_control_config.types.__string_min1_max8096_pattern_s.__stringMin1Max8096PatternS"
    ]
    """<p>The token that identifies which batch of results you want to see.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListControlPanelsResponse:
    out: ListControlPanelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ControlPanels") is not None:
        import capo_route53_recovery_control_config.types.__list_of_control_panel

        out["control_panels"] = (
            capo_route53_recovery_control_config.types.__list_of_control_panel._deserialize_json(
                data["ControlPanels"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
