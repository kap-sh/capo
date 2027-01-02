"""Generated from Smithy shape ``com.amazonaws.omics#CreateConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.configuration_arn
    import capo_omics.types.configuration_description
    import capo_omics.types.configuration_name
    import capo_omics.types.configuration_status
    import capo_omics.types.configuration_timestamp
    import capo_omics.types.configuration_uuid
    import capo_omics.types.run_configurations_response
    import capo_omics.types.tag_map


class CreateConfigurationResponse(TypedDict, closed=True):
    arn: NotRequired["capo_omics.types.configuration_arn.ConfigurationArn"]
    """<p>Unique resource identifier for the configuration.</p>"""
    uuid: NotRequired["capo_omics.types.configuration_uuid.ConfigurationUuid"]
    """<p>Unique identifier for the configuration.</p>"""
    name: NotRequired["capo_omics.types.configuration_name.ConfigurationName"]
    """<p>User-friendly name for the configuration.</p>"""
    description: NotRequired[
        "capo_omics.types.configuration_description.ConfigurationDescription"
    ]
    """<p>Description for the configuration.</p>"""
    run_configurations: NotRequired[
        "capo_omics.types.run_configurations_response.RunConfigurationsResponse"
    ]
    """<p>Run-specific configurations.</p>"""
    status: NotRequired["capo_omics.types.configuration_status.ConfigurationStatus"]
    """<p>Current configuration status.</p>"""
    creation_time: NotRequired[
        "capo_omics.types.configuration_timestamp.ConfigurationTimestamp"
    ]
    """<p>Configuration creation timestamp.</p>"""
    tags: NotRequired["capo_omics.types.tag_map.TagMap"]
    """<p>Tags for the configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateConfigurationResponse:
    out: CreateConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("uuid") is not None:
        out["uuid"] = data["uuid"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("runConfigurations") is not None:
        import capo_omics.types.run_configurations_response

        out["run_configurations"] = (
            capo_omics.types.run_configurations_response._deserialize_json(
                data["runConfigurations"]
            )
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("creationTime") is not None:
        import capo_omics.types.configuration_timestamp

        out["creation_time"] = (
            capo_omics.types.configuration_timestamp._deserialize_json(
                data["creationTime"]
            )
        )
    if data.get("tags") is not None:
        import capo_omics.types.tag_map

        out["tags"] = capo_omics.types.tag_map._deserialize_json(data["tags"])
    return out
