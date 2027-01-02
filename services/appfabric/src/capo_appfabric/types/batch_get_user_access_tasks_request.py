"""Generated from Smithy shape ``com.amazonaws.appfabric#BatchGetUserAccessTasksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appfabric.types.identifier
    import capo_appfabric.types.task_id_list


class BatchGetUserAccessTasksRequest(TypedDict, closed=True):
    app_bundle_identifier: "capo_appfabric.types.identifier.Identifier"
    """<p>The Amazon Resource Name (ARN) or Universal Unique Identifier (UUID) of the app bundle to use for the request.</p>"""
    task_id_list: "capo_appfabric.types.task_id_list.TaskIdList"
    """<p>The tasks IDs to use for the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetUserAccessTasksRequest) -> dict:
    out: dict = {}
    out["appBundleIdentifier"] = value["app_bundle_identifier"]
    import capo_appfabric.types.task_id_list

    out["taskIdList"] = capo_appfabric.types.task_id_list._serialize_json(
        value["task_id_list"]
    )
    return out
