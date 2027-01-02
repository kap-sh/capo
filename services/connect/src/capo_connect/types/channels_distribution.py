"""Generated from Smithy shape ``com.amazonaws.connect#ChannelsDistribution``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.aws_region
    import capo_connect.types.boolean


class ChannelsDistribution(TypedDict, closed=True):
    region: "capo_connect.types.aws_region.AwsRegion"
    """<p>The Amazon Web Services Region that this channels distribution applies to.</p>"""
    enabled: "capo_connect.types.boolean.Boolean"
    """<p>Specifies whether the Region is enabled. At least one Region must be enabled. The result depends on how many Regions you enable:</p> <ul> <li> <p>If you enable only one Region, that Region receives all telephony and agent traffic, and agent sign-in uses only that Region. That Region also handles customer first callbacks that haven't been dialed yet, and new ones.</p> </li> <li> <p>If you enable both Regions, telephony and agent traffic are split evenly, and agent sign-in uses both Regions. Queued callbacks don't shift. Each one stays in the Region that's handling it.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ChannelsDistribution) -> dict:
    out: dict = {}
    out["Region"] = value["region"]
    out["Enabled"] = value.get("enabled", False)
    return out


def _deserialize_json(data: dict) -> ChannelsDistribution:
    out: ChannelsDistribution = {}  # type: ignore[typeddict-item]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    else:
        out["region"] = ""
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    else:
        out["enabled"] = False
    return out
