"""Generated from Smithy shape ``com.amazonaws.appconfig#Deployment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.applied_extensions
    import capo_appconfig.types.arn
    import capo_appconfig.types.deployment_events
    import capo_appconfig.types.deployment_state
    import capo_appconfig.types.description
    import capo_appconfig.types.growth_type
    import capo_appconfig.types.id
    import capo_appconfig.types.integer
    import capo_appconfig.types.iso8601_date_time
    import capo_appconfig.types.kms_key_identifier
    import capo_appconfig.types.minutes_between0_and24_hours
    import capo_appconfig.types.name
    import capo_appconfig.types.percentage
    import capo_appconfig.types.uri
    import capo_appconfig.types.version
    import capo_appconfig.types.version_label


class Deployment(TypedDict, closed=True):
    application_id: NotRequired["capo_appconfig.types.id.Id"]
    """<p>The ID of the application that was deployed.</p>"""
    environment_id: NotRequired["capo_appconfig.types.id.Id"]
    """<p>The ID of the environment that was deployed.</p>"""
    deployment_strategy_id: NotRequired["capo_appconfig.types.id.Id"]
    """<p>The ID of the deployment strategy that was deployed.</p>"""
    configuration_profile_id: NotRequired["capo_appconfig.types.id.Id"]
    """<p>The ID of the configuration profile that was deployed.</p>"""
    deployment_number: "capo_appconfig.types.integer.Integer"
    """<p>The sequence number of the deployment.</p>"""
    configuration_name: NotRequired["capo_appconfig.types.name.Name"]
    """<p>The name of the configuration.</p>"""
    configuration_location_uri: NotRequired["capo_appconfig.types.uri.Uri"]
    """<p>Information about the source location of the configuration.</p>"""
    configuration_version: NotRequired["capo_appconfig.types.version.Version"]
    """<p>The configuration version that was deployed.</p>"""
    description: NotRequired["capo_appconfig.types.description.Description"]
    """<p>The description of the deployment.</p>"""
    deployment_duration_in_minutes: (
        "capo_appconfig.types.minutes_between0_and24_hours.MinutesBetween0And24Hours"
    )
    """<p>Total amount of time the deployment lasted.</p>"""
    growth_type: NotRequired["capo_appconfig.types.growth_type.GrowthType"]
    """<p>The algorithm used to define how percentage grew over time.</p>"""
    growth_factor: NotRequired["capo_appconfig.types.percentage.Percentage"]
    """<p>The percentage of targets to receive a deployed configuration during each interval.</p>"""
    final_bake_time_in_minutes: (
        "capo_appconfig.types.minutes_between0_and24_hours.MinutesBetween0And24Hours"
    )
    """<p>The amount of time that AppConfig monitored for alarms before considering the deployment to be complete and no longer eligible for automatic rollback.</p>"""
    state: NotRequired["capo_appconfig.types.deployment_state.DeploymentState"]
    """<p>The state of the deployment.</p>"""
    event_log: NotRequired["capo_appconfig.types.deployment_events.DeploymentEvents"]
    """<p>A list containing all events related to a deployment. The most recent events are displayed first.</p>"""
    percentage_complete: NotRequired["capo_appconfig.types.percentage.Percentage"]
    """<p>The percentage of targets for which the deployment is available.</p>"""
    started_at: NotRequired["capo_appconfig.types.iso8601_date_time.Iso8601DateTime"]
    """<p>The time the deployment started.</p>"""
    completed_at: NotRequired["capo_appconfig.types.iso8601_date_time.Iso8601DateTime"]
    """<p>The time the deployment completed. </p>"""
    applied_extensions: NotRequired[
        "capo_appconfig.types.applied_extensions.AppliedExtensions"
    ]
    """<p>A list of extensions that were processed as part of the deployment. The extensions that were previously associated to the configuration profile, environment, or the application when <code>StartDeployment</code> was called.</p>"""
    kms_key_arn: NotRequired["capo_appconfig.types.arn.Arn"]
    """<p>The Amazon Resource Name of the Key Management Service key used to encrypt configuration data. You can encrypt secrets stored in Secrets Manager, Amazon Simple Storage Service (Amazon S3) objects encrypted with SSE-KMS, or secure string parameters stored in Amazon Web Services Systems Manager Parameter Store. </p>"""
    kms_key_identifier: NotRequired[
        "capo_appconfig.types.kms_key_identifier.KmsKeyIdentifier"
    ]
    """<p>The Key Management Service key identifier (key ID, key alias, or key ARN) provided when the resource was created or updated.</p>"""
    version_label: NotRequired["capo_appconfig.types.version_label.VersionLabel"]
    """<p>A user-defined label for an AppConfig hosted configuration version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Deployment:
    out: Deployment = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    if data.get("EnvironmentId") is not None:
        out["environment_id"] = data["EnvironmentId"]
    if data.get("DeploymentStrategyId") is not None:
        out["deployment_strategy_id"] = data["DeploymentStrategyId"]
    if data.get("ConfigurationProfileId") is not None:
        out["configuration_profile_id"] = data["ConfigurationProfileId"]
    if data.get("DeploymentNumber") is not None:
        out["deployment_number"] = data["DeploymentNumber"]
    else:
        out["deployment_number"] = 0
    if data.get("ConfigurationName") is not None:
        out["configuration_name"] = data["ConfigurationName"]
    if data.get("ConfigurationLocationUri") is not None:
        out["configuration_location_uri"] = data["ConfigurationLocationUri"]
    if data.get("ConfigurationVersion") is not None:
        out["configuration_version"] = data["ConfigurationVersion"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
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
    if data.get("EventLog") is not None:
        import capo_appconfig.types.deployment_events

        out["event_log"] = capo_appconfig.types.deployment_events._deserialize_json(
            data["EventLog"]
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
    if data.get("AppliedExtensions") is not None:
        import capo_appconfig.types.applied_extensions

        out["applied_extensions"] = (
            capo_appconfig.types.applied_extensions._deserialize_json(
                data["AppliedExtensions"]
            )
        )
    if data.get("KmsKeyArn") is not None:
        out["kms_key_arn"] = data["KmsKeyArn"]
    if data.get("KmsKeyIdentifier") is not None:
        out["kms_key_identifier"] = data["KmsKeyIdentifier"]
    if data.get("VersionLabel") is not None:
        out["version_label"] = data["VersionLabel"]
    return out
