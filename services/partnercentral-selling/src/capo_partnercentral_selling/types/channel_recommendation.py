"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ChannelRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.best_outreach_window_list
    import capo_partnercentral_selling.types.channel_name


class ChannelRecommendation(TypedDict, closed=True):
    recommended_channel: "capo_partnercentral_selling.types.channel_name.ChannelName"
    """<p>The recommended outreach channel for the group of similar leads. Valid values are <code>EMAIL</code> and <code>CALL</code>.</p>"""
    best_outreach_windows: NotRequired[
        "capo_partnercentral_selling.types.best_outreach_window_list.BestOutreachWindowList"
    ]
    """<p>The recommended day-specific outreach windows for the recommended channel, expressed in Coordinated Universal Time (UTC). Each window applies to one day, and more than one window can fall on the same day. This field is optional and appears only when window guidance is available.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ChannelRecommendation) -> dict:
    out: dict = {}
    out["RecommendedChannel"] = value["recommended_channel"]
    if "best_outreach_windows" in value:
        import capo_partnercentral_selling.types.best_outreach_window_list

        out["BestOutreachWindows"] = (
            capo_partnercentral_selling.types.best_outreach_window_list._serialize_aws_json_1_0(
                value["best_outreach_windows"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> ChannelRecommendation:
    out: ChannelRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("RecommendedChannel") is not None:
        out["recommended_channel"] = data["RecommendedChannel"]
    else:
        out["recommended_channel"] = ""
    if data.get("BestOutreachWindows") is not None:
        import capo_partnercentral_selling.types.best_outreach_window_list

        out["best_outreach_windows"] = (
            capo_partnercentral_selling.types.best_outreach_window_list._deserialize_aws_json_1_0(
                data["BestOutreachWindows"]
            )
        )
    return out
