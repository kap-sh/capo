"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#GetSuiteDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.amazon_resource_name
    import capo_iotdeviceadvisor.types.suite_definition_configuration
    import capo_iotdeviceadvisor.types.suite_definition_version
    import capo_iotdeviceadvisor.types.tag_map
    import capo_iotdeviceadvisor.types.timestamp
    import capo_iotdeviceadvisor.types.uuid


class GetSuiteDefinitionResponse(TypedDict, closed=True):
    suite_definition_id: NotRequired["capo_iotdeviceadvisor.types.uuid.UUID"]
    """<p>Suite definition ID of the suite definition.</p>"""
    suite_definition_arn: NotRequired[
        "capo_iotdeviceadvisor.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The ARN of the suite definition.</p>"""
    suite_definition_version: NotRequired[
        "capo_iotdeviceadvisor.types.suite_definition_version.SuiteDefinitionVersion"
    ]
    """<p>Suite definition version of the suite definition.</p>"""
    latest_version: NotRequired[
        "capo_iotdeviceadvisor.types.suite_definition_version.SuiteDefinitionVersion"
    ]
    """<p>Latest suite definition version of the suite definition.</p>"""
    suite_definition_configuration: NotRequired[
        "capo_iotdeviceadvisor.types.suite_definition_configuration.SuiteDefinitionConfiguration"
    ]
    """<p>Suite configuration of the suite definition.</p>"""
    created_at: NotRequired["capo_iotdeviceadvisor.types.timestamp.Timestamp"]
    """<p>Date (in Unix epoch time) when the suite definition was created.</p>"""
    last_modified_at: NotRequired["capo_iotdeviceadvisor.types.timestamp.Timestamp"]
    """<p>Date (in Unix epoch time) when the suite definition was last modified.</p>"""
    tags: NotRequired["capo_iotdeviceadvisor.types.tag_map.TagMap"]
    """<p>Tags attached to the suite definition.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSuiteDefinitionResponse:
    out: GetSuiteDefinitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("suiteDefinitionId") is not None:
        out["suite_definition_id"] = data["suiteDefinitionId"]
    if data.get("suiteDefinitionArn") is not None:
        out["suite_definition_arn"] = data["suiteDefinitionArn"]
    if data.get("suiteDefinitionVersion") is not None:
        out["suite_definition_version"] = data["suiteDefinitionVersion"]
    if data.get("latestVersion") is not None:
        out["latest_version"] = data["latestVersion"]
    if data.get("suiteDefinitionConfiguration") is not None:
        import capo_iotdeviceadvisor.types.suite_definition_configuration

        out["suite_definition_configuration"] = (
            capo_iotdeviceadvisor.types.suite_definition_configuration._deserialize_json(
                data["suiteDefinitionConfiguration"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_iotdeviceadvisor.types.timestamp

        out["created_at"] = capo_iotdeviceadvisor.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("lastModifiedAt") is not None:
        import capo_iotdeviceadvisor.types.timestamp

        out["last_modified_at"] = (
            capo_iotdeviceadvisor.types.timestamp._deserialize_json(
                data["lastModifiedAt"]
            )
        )
    if data.get("tags") is not None:
        import capo_iotdeviceadvisor.types.tag_map

        out["tags"] = capo_iotdeviceadvisor.types.tag_map._deserialize_json(
            data["tags"]
        )
    return out
