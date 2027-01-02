"""Generated from Smithy shape ``com.amazonaws.appconfig#DeploymentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.deployment_state
    import capo_appconfig.types.deployment_type
    import capo_appconfig.types.growth_type
    import capo_appconfig.types.id
    import capo_appconfig.types.integer
    import capo_appconfig.types.iso8601_date_time
    import capo_appconfig.types.minutes_between0_and24_hours
    import capo_appconfig.types.name
    import capo_appconfig.types.percentage
    import capo_appconfig.types.version
    import capo_appconfig.types.version_label


class DeploymentSummary(TypedDict, closed=True):
    deployment_number: "capo_appconfig.types.integer.Integer"
    """<p>The sequence number of the deployment.</p>"""
    configuration_profile_id: NotRequired["capo_appconfig.types.id.Id"]
    """<p>The ID of the configuration profile that was deployed.</p>"""
    configuration_name: NotRequired["capo_appconfig.types.name.Name"]
    """<p>The name of the configuration.</p>"""
    configuration_version: NotRequired["capo_appconfig.types.version.Version"]
    """<p>The version of the configuration.</p>"""
    deployment_duration_in_minutes: (
        "capo_appconfig.types.minutes_between0_and24_hours.MinutesBetween0And24Hours"
    )
    """<p>Total amount of time the deployment lasted.</p>"""
    growth_type: NotRequired["capo_appconfig.types.growth_type.GrowthType"]
    """<p>The algorithm used to define how percentage grows over time.</p>"""
    growth_factor: NotRequired["capo_appconfig.types.percentage.Percentage"]
    """<p>The percentage of targets to receive a deployed configuration during each interval.</p>"""
    final_bake_time_in_minutes: (
        "capo_appconfig.types.minutes_between0_and24_hours.MinutesBetween0And24Hours"
    )
    """<p>The amount of time that AppConfig monitors for alarms before considering the deployment to be complete and no longer eligible for automatic rollback.</p>"""
    state: NotRequired["capo_appconfig.types.deployment_state.DeploymentState"]
    """<p>The state of the deployment.</p>"""
    percentage_complete: NotRequired["capo_appconfig.types.percentage.Percentage"]
    """<p>The percentage of targets for which the deployment is available.</p>"""
    started_at: NotRequired["capo_appconfig.types.iso8601_date_time.Iso8601DateTime"]
    """<p>Time the deployment started.</p>"""
    completed_at: NotRequired["capo_appconfig.types.iso8601_date_time.Iso8601DateTime"]
    """<p>Time the deployment completed.</p>"""
    version_label: NotRequired["capo_appconfig.types.version_label.VersionLabel"]
    """<p>A user-defined label for an AppConfig hosted configuration version.</p>"""
    type: NotRequired["capo_appconfig.types.deployment_type.DeploymentType"]
    """<p>The type of deployment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeploymentSummary:
    out: DeploymentSummary = {}  # type: ignore[typeddict-item]
    if data.get("DeploymentNumber") is not None:
        out["deployment_number"] = data["DeploymentNumber"]
    else:
        out["deployment_number"] = 0
    if data.get("ConfigurationProfileId") is not None:
        out["configuration_profile_id"] = data["ConfigurationProfileId"]
    if data.get("ConfigurationName") is not None:
        out["configuration_name"] = data["ConfigurationName"]
    if data.get("ConfigurationVersion") is not None:
        out["configuration_version"] = data["ConfigurationVersion"]
    if data.get("DeploymentDurationInMinutes") is not None:
        out["deployment_duration_in_minutes"] = data["DeploymentDurationInMinutes"]
    else:
        out["deployment_duration_in_minutes"] = 0
    if data.get("GrowthType") is not None:
        import capo_appconfig.types.growth_type

        out["growth_type"] = capo_appconfig.types.growth_type._deserialize_json(
            data["GrowthType"]
        )
    if data.get("GrowthFactor") is not None:
        out["growth_factor"] = float(data["GrowthFactor"])
    if data.get("FinalBakeTimeInMinutes") is not None:
        out["final_bake_time_in_minutes"] = data["FinalBakeTimeInMinutes"]
    else:
        out["final_bake_time_in_minutes"] = 0
    if data.get("State") is not None:
        import capo_appconfig.types.deployment_state

        out["state"] = capo_appconfig.types.deployment_state._deserialize_json(
            data["State"]
        )
    if data.get("PercentageComplete") is not None:
        out["percentage_complete"] = float(data["PercentageComplete"])
    if data.get("StartedAt") is not None:
        import capo_appconfig.types.iso8601_date_time

        out["started_at"] = capo_appconfig.types.iso8601_date_time._deserialize_json(
            data["StartedAt"]
        )
    if data.get("CompletedAt") is not None:
        import capo_appconfig.types.iso8601_date_time

        out["completed_at"] = capo_appconfig.types.iso8601_date_time._deserialize_json(
            data["CompletedAt"]
        )
    if data.get("VersionLabel") is not None:
        out["version_label"] = data["VersionLabel"]
    if data.get("Type") is not None:
        import capo_appconfig.types.deployment_type

        out["type"] = capo_appconfig.types.deployment_type._deserialize_json(
            data["Type"]
        )
    return out
