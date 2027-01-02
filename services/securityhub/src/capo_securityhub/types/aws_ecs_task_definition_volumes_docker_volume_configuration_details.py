"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsTaskDefinitionVolumesDockerVolumeConfigurationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean
    import capo_securityhub.types.field_map
    import capo_securityhub.types.non_empty_string


class AwsEcsTaskDefinitionVolumesDockerVolumeConfigurationDetails(
    TypedDict, closed=True
):
    autoprovision: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Whether to create the Docker volume automatically if it does not already exist.</p>"""
    driver: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The Docker volume driver to use.</p>"""
    driver_opts: NotRequired["capo_securityhub.types.field_map.FieldMap"]
    """<p>A map of Docker driver-specific options that are passed through.</p>"""
    labels: NotRequired["capo_securityhub.types.field_map.FieldMap"]
    """<p>Custom metadata to add to the Docker volume.</p>"""
    scope: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The scope for the Docker volume that determines its lifecycle. Docker volumes that are scoped to a task are provisioned automatically when the task starts and destroyed when the task stops. Docker volumes that are shared persist after the task stops. Valid values are <code>shared</code> or <code>task</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsEcsTaskDefinitionVolumesDockerVolumeConfigurationDetails,
) -> dict:
    out: dict = {}
    if "autoprovision" in value:
        out["Autoprovision"] = value["autoprovision"]
    if "driver" in value:
        out["Driver"] = value["driver"]
    if "driver_opts" in value:
        import capo_securityhub.types.field_map

        out["DriverOpts"] = capo_securityhub.types.field_map._serialize_json(
            value["driver_opts"]
        )
    if "labels" in value:
        import capo_securityhub.types.field_map

        out["Labels"] = capo_securityhub.types.field_map._serialize_json(
            value["labels"]
        )
    if "scope" in value:
        out["Scope"] = value["scope"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsEcsTaskDefinitionVolumesDockerVolumeConfigurationDetails:
    out: AwsEcsTaskDefinitionVolumesDockerVolumeConfigurationDetails = {}  # type: ignore[typeddict-item]
    if data.get("Autoprovision") is not None:
        out["autoprovision"] = data["Autoprovision"]
    if data.get("Driver") is not None:
        out["driver"] = data["Driver"]
    if data.get("DriverOpts") is not None:
        import capo_securityhub.types.field_map

        out["driver_opts"] = capo_securityhub.types.field_map._deserialize_json(
            data["DriverOpts"]
        )
    if data.get("Labels") is not None:
        import capo_securityhub.types.field_map

        out["labels"] = capo_securityhub.types.field_map._deserialize_json(
            data["Labels"]
        )
    if data.get("Scope") is not None:
        out["scope"] = data["Scope"]
    return out
