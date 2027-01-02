"""Generated from Smithy shape ``com.amazonaws.iot#DescribeSecurityProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.additional_metrics_to_retain_list
    import capo_iot.types.additional_metrics_to_retain_v2_list
    import capo_iot.types.alert_targets
    import capo_iot.types.behaviors
    import capo_iot.types.metrics_export_config
    import capo_iot.types.security_profile_arn
    import capo_iot.types.security_profile_description
    import capo_iot.types.security_profile_name
    import capo_iot.types.timestamp
    import capo_iot.types.version


class DescribeSecurityProfileResponse(TypedDict, closed=True):
    security_profile_name: NotRequired[
        "capo_iot.types.security_profile_name.SecurityProfileName"
    ]
    """<p>The name of the security profile.</p>"""
    security_profile_arn: NotRequired[
        "capo_iot.types.security_profile_arn.SecurityProfileArn"
    ]
    """<p>The ARN of the security profile.</p>"""
    security_profile_description: NotRequired[
        "capo_iot.types.security_profile_description.SecurityProfileDescription"
    ]
    """<p>A description of the security profile (associated with the security profile when it was created or updated).</p>"""
    behaviors: NotRequired["capo_iot.types.behaviors.Behaviors"]
    """<p>Specifies the behaviors that, when violated by a device (thing), cause an alert.</p>"""
    alert_targets: NotRequired["capo_iot.types.alert_targets.AlertTargets"]
    """<p>Where the alerts are sent. (Alerts are always sent to the console.)</p>"""
    additional_metrics_to_retain: NotRequired[
        "capo_iot.types.additional_metrics_to_retain_list.AdditionalMetricsToRetainList"
    ]
    """<p> <i>Please use <a>DescribeSecurityProfileResponse$additionalMetricsToRetainV2</a> instead.</i> </p> <p>A list of metrics whose data is retained (stored). By default, data is retained for any metric used in the profile's <code>behaviors</code>, but it is also retained for any metric specified here.</p>"""
    additional_metrics_to_retain_v2: NotRequired[
        "capo_iot.types.additional_metrics_to_retain_v2_list.AdditionalMetricsToRetainV2List"
    ]
    """<p>A list of metrics whose data is retained (stored). By default, data is retained for any metric used in the profile's behaviors, but it is also retained for any metric specified here.</p>"""
    version: "capo_iot.types.version.Version"
    """<p>The version of the security profile. A new version is generated whenever the security profile is updated.</p>"""
    creation_date: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p>The time the security profile was created.</p>"""
    last_modified_date: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p>The time the security profile was last modified.</p>"""
    metrics_export_config: NotRequired[
        "capo_iot.types.metrics_export_config.MetricsExportConfig"
    ]
    """<p>Specifies the MQTT topic and role ARN required for metric export.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeSecurityProfileResponse:
    out: DescribeSecurityProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("securityProfileName") is not None:
        out["security_profile_name"] = data["securityProfileName"]
    if data.get("securityProfileArn") is not None:
        out["security_profile_arn"] = data["securityProfileArn"]
    if data.get("securityProfileDescription") is not None:
        out["security_profile_description"] = data["securityProfileDescription"]
    if data.get("behaviors") is not None:
        import capo_iot.types.behaviors

        out["behaviors"] = capo_iot.types.behaviors._deserialize_json(data["behaviors"])
    if data.get("alertTargets") is not None:
        import capo_iot.types.alert_targets

        out["alert_targets"] = capo_iot.types.alert_targets._deserialize_json(
            data["alertTargets"]
        )
    if data.get("additionalMetricsToRetain") is not None:
        import capo_iot.types.additional_metrics_to_retain_list

        out["additional_metrics_to_retain"] = (
            capo_iot.types.additional_metrics_to_retain_list._deserialize_json(
                data["additionalMetricsToRetain"]
            )
        )
    if data.get("additionalMetricsToRetainV2") is not None:
        import capo_iot.types.additional_metrics_to_retain_v2_list

        out["additional_metrics_to_retain_v2"] = (
            capo_iot.types.additional_metrics_to_retain_v2_list._deserialize_json(
                data["additionalMetricsToRetainV2"]
            )
        )
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = 0
    if data.get("creationDate") is not None:
        import capo_iot.types.timestamp

        out["creation_date"] = capo_iot.types.timestamp._deserialize_json(
            data["creationDate"]
        )
    if data.get("lastModifiedDate") is not None:
        import capo_iot.types.timestamp

        out["last_modified_date"] = capo_iot.types.timestamp._deserialize_json(
            data["lastModifiedDate"]
        )
    if data.get("metricsExportConfig") is not None:
        import capo_iot.types.metrics_export_config

        out["metrics_export_config"] = (
            capo_iot.types.metrics_export_config._deserialize_json(
                data["metricsExportConfig"]
            )
        )
    return out
