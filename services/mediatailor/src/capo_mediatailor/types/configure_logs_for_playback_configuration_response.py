"""Generated from Smithy shape ``com.amazonaws.mediatailor#ConfigureLogsForPlaybackConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__integer
    import capo_mediatailor.types.__list_of_logging_strategies
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.ads_interaction_log
    import capo_mediatailor.types.manifest_service_interaction_log


class ConfigureLogsForPlaybackConfigurationResponse(TypedDict, closed=True):
    percent_enabled: "capo_mediatailor.types.__integer.__integer"
    """<p>The percentage of session logs that MediaTailor sends to your Cloudwatch Logs account.</p>"""
    playback_configuration_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the playback configuration.</p>"""
    enabled_logging_strategies: NotRequired[
        "capo_mediatailor.types.__list_of_logging_strategies.__listOfLoggingStrategies"
    ]
    """<p>The method used for collecting logs from AWS Elemental MediaTailor. <code>LEGACY_CLOUDWATCH</code> indicates that MediaTailor is sending logs directly to Amazon CloudWatch Logs. <code>VENDED_LOGS</code> indicates that MediaTailor is sending logs to CloudWatch, which then vends the logs to your destination of choice. Supported destinations are CloudWatch Logs log group, Amazon S3 bucket, and Amazon Data Firehose stream. </p>"""
    ads_interaction_log: NotRequired[
        "capo_mediatailor.types.ads_interaction_log.AdsInteractionLog"
    ]
    """<p>The event types that MediaTailor emits in logs for interactions with the ADS.</p>"""
    manifest_service_interaction_log: NotRequired[
        "capo_mediatailor.types.manifest_service_interaction_log.ManifestServiceInteractionLog"
    ]
    """<p>The event types that MediaTailor emits in logs for interactions with the origin server.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfigureLogsForPlaybackConfigurationResponse:
    out: ConfigureLogsForPlaybackConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("PercentEnabled") is not None:
        out["percent_enabled"] = data["PercentEnabled"]
    else:
        out["percent_enabled"] = 0
    if data.get("PlaybackConfigurationName") is not None:
        out["playback_configuration_name"] = data["PlaybackConfigurationName"]
    if data.get("EnabledLoggingStrategies") is not None:
        import capo_mediatailor.types.__list_of_logging_strategies

        out["enabled_logging_strategies"] = (
            capo_mediatailor.types.__list_of_logging_strategies._deserialize_json(
                data["EnabledLoggingStrategies"]
            )
        )
    if data.get("AdsInteractionLog") is not None:
        import capo_mediatailor.types.ads_interaction_log

        out["ads_interaction_log"] = (
            capo_mediatailor.types.ads_interaction_log._deserialize_json(
                data["AdsInteractionLog"]
            )
        )
    if data.get("ManifestServiceInteractionLog") is not None:
        import capo_mediatailor.types.manifest_service_interaction_log

        out["manifest_service_interaction_log"] = (
            capo_mediatailor.types.manifest_service_interaction_log._deserialize_json(
                data["ManifestServiceInteractionLog"]
            )
        )
    return out
