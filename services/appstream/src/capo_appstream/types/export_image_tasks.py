"""Generated from Smithy shape ``com.amazonaws.appstream#ExportImageTasks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.export_image_task

ExportImageTasks: TypeAlias = list[
    "capo_appstream.types.export_image_task.ExportImageTask"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExportImageTasks:
    import capo_appstream.types.export_image_task

    out: ExportImageTasks = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appstream.types.export_image_task._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ExportImageTasks:
    import capo_appstream.types.export_image_task

    out: ExportImageTasks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.export_image_task._deserialize_cbor(item))
    return out
