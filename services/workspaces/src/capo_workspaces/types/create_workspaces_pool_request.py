"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateWorkspacesPoolRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.application_settings_request
    import capo_workspaces.types.bundle_id
    import capo_workspaces.types.capacity
    import capo_workspaces.types.directory_id
    import capo_workspaces.types.pools_running_mode
    import capo_workspaces.types.tag_list
    import capo_workspaces.types.timeout_settings
    import capo_workspaces.types.update_description
    import capo_workspaces.types.workspaces_pool_name


class CreateWorkspacesPoolRequest(TypedDict, closed=True):
    pool_name: "capo_workspaces.types.workspaces_pool_name.WorkspacesPoolName"
    """<p>The name of the pool.</p>"""
    description: "capo_workspaces.types.update_description.UpdateDescription"
    """<p>The pool description.</p>"""
    bundle_id: "capo_workspaces.types.bundle_id.BundleId"
    """<p>The identifier of the bundle for the pool.</p>"""
    directory_id: "capo_workspaces.types.directory_id.DirectoryId"
    """<p>The identifier of the directory for the pool.</p>"""
    capacity: "capo_workspaces.types.capacity.Capacity"
    """<p>The user capacity of the pool.</p>"""
    tags: NotRequired["capo_workspaces.types.tag_list.TagList"]
    """<p>The tags for the pool.</p>"""
    application_settings: NotRequired[
        "capo_workspaces.types.application_settings_request.ApplicationSettingsRequest"
    ]
    """<p>Indicates the application settings of the pool.</p>"""
    timeout_settings: NotRequired[
        "capo_workspaces.types.timeout_settings.TimeoutSettings"
    ]
    """<p>Indicates the timeout settings of the pool.</p>"""
    running_mode: NotRequired[
        "capo_workspaces.types.pools_running_mode.PoolsRunningMode"
    ]
    """<p>The running mode for the pool.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateWorkspacesPoolRequest) -> dict:
    out: dict = {}
    out["PoolName"] = value["pool_name"]
    out["Description"] = value["description"]
    out["BundleId"] = value["bundle_id"]
    out["DirectoryId"] = value["directory_id"]
    import capo_workspaces.types.capacity

    out["Capacity"] = capo_workspaces.types.capacity._serialize_aws_json_1_1(
        value["capacity"]
    )
    if "tags" in value:
        import capo_workspaces.types.tag_list

        out["Tags"] = capo_workspaces.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    if "application_settings" in value:
        import capo_workspaces.types.application_settings_request

        out["ApplicationSettings"] = (
            capo_workspaces.types.application_settings_request._serialize_aws_json_1_1(
                value["application_settings"]
            )
        )
    if "timeout_settings" in value:
        import capo_workspaces.types.timeout_settings

        out["TimeoutSettings"] = (
            capo_workspaces.types.timeout_settings._serialize_aws_json_1_1(
                value["timeout_settings"]
            )
        )
    if "running_mode" in value:
        import capo_workspaces.types.pools_running_mode

        out["RunningMode"] = (
            capo_workspaces.types.pools_running_mode._serialize_aws_json_1_1(
                value["running_mode"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateWorkspacesPoolRequest) -> dict:
    out: dict = {}
    out["PoolName"] = value["pool_name"]
    out["Description"] = value["description"]
    out["BundleId"] = value["bundle_id"]
    out["DirectoryId"] = value["directory_id"]
    import capo_workspaces.types.capacity

    out["Capacity"] = capo_workspaces.types.capacity._serialize_cbor(value["capacity"])
    if "tags" in value:
        import capo_workspaces.types.tag_list

        out["Tags"] = capo_workspaces.types.tag_list._serialize_cbor(value["tags"])
    if "application_settings" in value:
        import capo_workspaces.types.application_settings_request

        out["ApplicationSettings"] = (
            capo_workspaces.types.application_settings_request._serialize_cbor(
                value["application_settings"]
            )
        )
    if "timeout_settings" in value:
        import capo_workspaces.types.timeout_settings

        out["TimeoutSettings"] = capo_workspaces.types.timeout_settings._serialize_cbor(
            value["timeout_settings"]
        )
    if "running_mode" in value:
        import capo_workspaces.types.pools_running_mode

        out["RunningMode"] = capo_workspaces.types.pools_running_mode._serialize_cbor(
            value["running_mode"]
        )
    return out
