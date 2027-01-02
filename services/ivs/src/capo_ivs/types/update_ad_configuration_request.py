"""Generated from Smithy shape ``com.amazonaws.ivs#UpdateAdConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.ad_configuration_arn
    import capo_ivs.types.ad_configuration_name
    import capo_ivs.types.media_tailor_playback_configurations_list
    import capo_ivs.types.post_roll_configuration


class UpdateAdConfigurationRequest(TypedDict, closed=True):
    arn: "capo_ivs.types.ad_configuration_arn.AdConfigurationArn"
    """<p>ARN of the ad configuration to be updated.</p>"""
    name: NotRequired["capo_ivs.types.ad_configuration_name.AdConfigurationName"]
    """<p>Ad configuration name. The value does not need to be unique.</p>"""
    media_tailor_playback_configurations: NotRequired[
        "capo_ivs.types.media_tailor_playback_configurations_list.MediaTailorPlaybackConfigurationsList"
    ]
    """<p>List of integration configurations with MediaTailor resources. The first item in the list is the default playback configuration used for the ad configuration. To select a different configuration per viewing session, see <a href="https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/private-channels-generate-tokens.html">Generate and Sign IVS Playback Tokens</a>.</p>"""
    post_roll_configuration: NotRequired[
        "capo_ivs.types.post_roll_configuration.PostRollConfiguration"
    ]
    """<p>Configuration for the post-roll ad break to use for this ad configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAdConfigurationRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    if "name" in value:
        out["name"] = value["name"]
    if "media_tailor_playback_configurations" in value:
        import capo_ivs.types.media_tailor_playback_configurations_list

        out["mediaTailorPlaybackConfigurations"] = (
            capo_ivs.types.media_tailor_playback_configurations_list._serialize_json(
                value["media_tailor_playback_configurations"]
            )
        )
    if "post_roll_configuration" in value:
        import capo_ivs.types.post_roll_configuration

        out["postRollConfiguration"] = (
            capo_ivs.types.post_roll_configuration._serialize_json(
                value["post_roll_configuration"]
            )
        )
    return out
