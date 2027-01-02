"""Generated from Smithy shape ``com.amazonaws.appstream#ListExportImageTasksResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.export_image_tasks
    import capo_appstream.types.string


class ListExportImageTasksResult(TypedDict, closed=True):
    export_image_tasks: NotRequired[
        "capo_appstream.types.export_image_tasks.ExportImageTasks"
    ]
    """<p>The list of export image tasks that match the specified criteria.</p>"""
    next_token: NotRequired["capo_appstream.types.string.String"]
    """<p>The pagination token to use for retrieving the next page of results. This field is only present when there are more results available.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListExportImageTasksResult:
    out: ListExportImageTasksResult = {}  # type: ignore[typeddict-item]
    if data.get("ExportImageTasks") is not None:
        import capo_appstream.types.export_image_tasks

        out["export_image_tasks"] = (
            capo_appstream.types.export_image_tasks._deserialize_aws_json_1_1(
                data["ExportImageTasks"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListExportImageTasksResult:
    out: ListExportImageTasksResult = {}  # type: ignore[typeddict-item]
    if data.get("ExportImageTasks") is not None:
        import capo_appstream.types.export_image_tasks

        out["export_image_tasks"] = (
            capo_appstream.types.export_image_tasks._deserialize_cbor(
                data["ExportImageTasks"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
