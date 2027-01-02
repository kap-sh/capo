"""Generated from Smithy shape ``com.amazonaws.iot#UpdateSecurityProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.additional_metrics_to_retain_list
    import capo_iot.types.additional_metrics_to_retain_v2_list
    import capo_iot.types.alert_targets
    import capo_iot.types.behaviors
    import capo_iot.types.delete_additional_metrics_to_retain
    import capo_iot.types.delete_alert_targets
    import capo_iot.types.delete_behaviors
    import capo_iot.types.delete_metrics_export_config
    import capo_iot.types.metrics_export_config
    import capo_iot.types.optional_version
    import capo_iot.types.security_profile_description
    import capo_iot.types.security_profile_name


class UpdateSecurityProfileRequest(TypedDict, closed=True):
    security_profile_name: "capo_iot.types.security_profile_name.SecurityProfileName"
    """<p>The name of the security profile you want to update.</p>"""
    security_profile_description: NotRequired[
        "capo_iot.types.security_profile_description.SecurityProfileDescription"
    ]
    """<p>A description of the security profile.</p>"""
    behaviors: NotRequired["capo_iot.types.behaviors.Behaviors"]
    """<p>Specifies the behaviors that, when violated by a device (thing), cause an alert.</p>"""
    alert_targets: NotRequired["capo_iot.types.alert_targets.AlertTargets"]
    """<p>Where the alerts are sent. (Alerts are always sent to the console.)</p>"""
    additional_metrics_to_retain: NotRequired[
        "capo_iot.types.additional_metrics_to_retain_list.AdditionalMetricsToRetainList"
    ]
    """<p> <i>Please use <a>UpdateSecurityProfileRequest$additionalMetricsToRetainV2</a> instead.</i> </p> <p>A list of metrics whose data is retained (stored). By default, data is retained for any metric used in the profile's <code>behaviors</code>, but it is also retained for any metric specified here. Can be used with custom metrics; cannot be used with dimensions.</p>"""
    additional_metrics_to_retain_v2: NotRequired[
        "capo_iot.types.additional_metrics_to_retain_v2_list.AdditionalMetricsToRetainV2List"
    ]
    """<p>A list of metrics whose data is retained (stored). By default, data is retained for any metric used in the profile's behaviors, but it is also retained for any metric specified here. Can be used with custom metrics; cannot be used with dimensions.</p>"""
    delete_behaviors: NotRequired["capo_iot.types.delete_behaviors.DeleteBehaviors"]
    """<p>If true, delete all <code>behaviors</code> defined for this security profile. If any <code>behaviors</code> are defined in the current invocation, an exception occurs.</p>"""
    delete_alert_targets: NotRequired[
        "capo_iot.types.delete_alert_targets.DeleteAlertTargets"
    ]
    """<p>If true, delete all <code>alertTargets</code> defined for this security profile. If any <code>alertTargets</code> are defined in the current invocation, an exception occurs.</p>"""
    delete_additional_metrics_to_retain: NotRequired[
        "capo_iot.types.delete_additional_metrics_to_retain.DeleteAdditionalMetricsToRetain"
    ]
    """<p>If true, delete all <code>additionalMetricsToRetain</code> defined for this security profile. If any <code>additionalMetricsToRetain</code> are defined in the current invocation, an exception occurs.</p>"""
    expected_version: NotRequired["capo_iot.types.optional_version.OptionalVersion"]
    """<p>The expected version of the security profile. A new version is generated whenever the security profile is updated. If you specify a value that is different from the actual version, a <code>VersionConflictException</code> is thrown.</p>"""
    metrics_export_config: NotRequired[
        "capo_iot.types.metrics_export_config.MetricsExportConfig"
    ]
    """<p>Specifies the MQTT topic and role ARN required for metric export.</p>"""
    delete_metrics_export_config: NotRequired[
        "capo_iot.types.delete_metrics_export_config.DeleteMetricsExportConfig"
    ]
    """<p>Set the value as true to delete metrics export related configurations.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSecurityProfileRequest) -> dict:
    out: dict = {}
    if "security_profile_description" in value:
        out["securityProfileDescription"] = value["security_profile_description"]
    if "behaviors" in value:
        import capo_iot.types.behaviors

        out["behaviors"] = capo_iot.types.behaviors._serialize_json(value["behaviors"])
    if "alert_targets" in value:
        import capo_iot.types.alert_targets

        out["alertTargets"] = capo_iot.types.alert_targets._serialize_json(
            value["alert_targets"]
        )
    if "additional_metrics_to_retain" in value:
        import capo_iot.types.additional_metrics_to_retain_list

        out["additionalMetricsToRetain"] = (
            capo_iot.types.additional_metrics_to_retain_list._serialize_json(
                value["additional_metrics_to_retain"]
            )
        )
    if "additional_metrics_to_retain_v2" in value:
        import capo_iot.types.additional_metrics_to_retain_v2_list

        out["additionalMetricsToRetainV2"] = (
            capo_iot.types.additional_metrics_to_retain_v2_list._serialize_json(
                value["additional_metrics_to_retain_v2"]
            )
        )
    if "delete_behaviors" in value:
        out["deleteBehaviors"] = value["delete_behaviors"]
    if "delete_alert_targets" in value:
        out["deleteAlertTargets"] = value["delete_alert_targets"]
    if "delete_additional_metrics_to_retain" in value:
        out["deleteAdditionalMetricsToRetain"] = value[
            "delete_additional_metrics_to_retain"
        ]
    if "metrics_export_config" in value:
        import capo_iot.types.metrics_export_config

        out["metricsExportConfig"] = (
            capo_iot.types.metrics_export_config._serialize_json(
                value["metrics_export_config"]
            )
        )
    if "delete_metrics_export_config" in value:
        out["deleteMetricsExportConfig"] = value["delete_metrics_export_config"]
    return out
