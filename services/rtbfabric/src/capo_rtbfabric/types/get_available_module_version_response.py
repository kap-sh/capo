"""Generated from Smithy shape ``com.amazonaws.rtbfabric#GetAvailableModuleVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_rtbfabric.types.configurable_action_list
    import capo_rtbfabric.types.configuration_schema
    import capo_rtbfabric.types.module_id
    import capo_rtbfabric.types.module_permission_list
    import capo_rtbfabric.types.module_version_arn
    import capo_rtbfabric.types.module_version_status
    import capo_rtbfabric.types.release_notes
    import capo_rtbfabric.types.semantic_version


class GetAvailableModuleVersionResponse(TypedDict, closed=True):
    module_id: "capo_rtbfabric.types.module_id.ModuleId"
    """<p>The module's ID.</p>"""
    version: "capo_rtbfabric.types.semantic_version.SemanticVersion"
    """<p>The version.</p>"""
    module_version_arn: "capo_rtbfabric.types.module_version_arn.ModuleVersionArn"
    """<p>The version's ARN.</p>"""
    status: "capo_rtbfabric.types.module_version_status.ModuleVersionStatus"
    """<p>ACTIVE or DEPRECATED.</p>"""
    permissions: "capo_rtbfabric.types.module_permission_list.ModulePermissionList"
    """<p>The data-access grants the version holds.</p>"""
    configurable_actions: (
        "capo_rtbfabric.types.configurable_action_list.ConfigurableActionList"
    )
    """<p>The capabilities that you can turn on when you attach the version.</p>"""
    configuration_schema: NotRequired[
        "capo_rtbfabric.types.configuration_schema.ConfigurationSchema"
    ]
    """<p>The JSON Schema for the parameters that you can set in <code>configurationValues</code> when you attach the version.</p>"""
    release_notes: NotRequired["capo_rtbfabric.types.release_notes.ReleaseNotes"]
    """<p>The vendor's release notes.</p>"""
    created_at: "datetime.datetime"
    """<p>The time when the version was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The time when the version last changed.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAvailableModuleVersionResponse) -> dict:
    out: dict = {}
    out["moduleId"] = value["module_id"]
    out["version"] = value["version"]
    out["moduleVersionArn"] = value["module_version_arn"]
    import capo_rtbfabric.types.module_version_status

    out["status"] = capo_rtbfabric.types.module_version_status.serialize_json(
        value["status"]
    )
    import capo_rtbfabric.types.module_permission_list

    out["permissions"] = capo_rtbfabric.types.module_permission_list.serialize_json(
        value["permissions"]
    )
    import capo_rtbfabric.types.configurable_action_list

    out["configurableActions"] = (
        capo_rtbfabric.types.configurable_action_list.serialize_json(
            value["configurable_actions"]
        )
    )
    if "configuration_schema" in value:
        out["configurationSchema"] = value["configuration_schema"]
    if "release_notes" in value:
        out["releaseNotes"] = value["release_notes"]
    import capo_rtbfabric.types._prelude.timestamp

    out["createdAt"] = capo_rtbfabric.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    import capo_rtbfabric.types._prelude.timestamp

    out["updatedAt"] = capo_rtbfabric.types._prelude.timestamp.serialize_json(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> GetAvailableModuleVersionResponse:
    out: GetAvailableModuleVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("moduleId") is not None:
        out["module_id"] = data["moduleId"]
    else:
        out["module_id"] = ""
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = ""
    if data.get("moduleVersionArn") is not None:
        out["module_version_arn"] = data["moduleVersionArn"]
    else:
        out["module_version_arn"] = ""
    if data.get("status") is not None:
        import capo_rtbfabric.types.module_version_status

        out["status"] = capo_rtbfabric.types.module_version_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_rtbfabric.types.module_version_status.ModuleVersionStatus", ""
        )
    if data.get("permissions") is not None:
        import capo_rtbfabric.types.module_permission_list

        out["permissions"] = (
            capo_rtbfabric.types.module_permission_list.deserialize_json(
                data["permissions"]
            )
        )
    else:
        out["permissions"] = []
    if data.get("configurableActions") is not None:
        import capo_rtbfabric.types.configurable_action_list

        out["configurable_actions"] = (
            capo_rtbfabric.types.configurable_action_list.deserialize_json(
                data["configurableActions"]
            )
        )
    else:
        out["configurable_actions"] = []
    if data.get("configurationSchema") is not None:
        out["configuration_schema"] = data["configurationSchema"]
    if data.get("releaseNotes") is not None:
        out["release_notes"] = data["releaseNotes"]
    if data.get("createdAt") is not None:
        import capo_rtbfabric.types._prelude.timestamp

        out["created_at"] = capo_rtbfabric.types._prelude.timestamp.deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_rtbfabric.types._prelude.timestamp

        out["updated_at"] = capo_rtbfabric.types._prelude.timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
