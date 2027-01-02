"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateInstanceMarketOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_spot_market_options_request
    import capo_ec2.types.market_type


class LaunchTemplateInstanceMarketOptionsRequest(TypedDict, closed=True):
    market_type: NotRequired["capo_ec2.types.market_type.MarketType"]
    """<p>The market type.</p>"""
    spot_options: NotRequired[
        "capo_ec2.types.launch_template_spot_market_options_request.LaunchTemplateSpotMarketOptionsRequest"
    ]
    """<p>The options for Spot Instances.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LaunchTemplateInstanceMarketOptionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "market_type" in value:
        import capo_ec2.types.market_type

        capo_ec2.types.market_type._serialize_ec2_query(
            value["market_type"], pairs, f"{key_prefix}MarketType"
        )
    if "spot_options" in value:
        import capo_ec2.types.launch_template_spot_market_options_request

        capo_ec2.types.launch_template_spot_market_options_request._serialize_ec2_query(
            value["spot_options"], pairs, f"{key_prefix}SpotOptions"
        )
