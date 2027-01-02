"""Generated from Smithy shape ``com.amazonaws.ivs#GetAdConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.ad_configuration_arn


class GetAdConfigurationRequest(TypedDict, closed=True):
    arn: "capo_ivs.types.ad_configuration_arn.AdConfigurationArn"
    """<p>ARN of the ad configuration to be retrieved.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAdConfigurationRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
