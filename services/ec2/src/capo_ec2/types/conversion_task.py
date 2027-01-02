"""Generated from Smithy shape ``com.amazonaws.ec2#ConversionTask``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.conversion_task_state
    import capo_ec2.types.import_instance_task_details
    import capo_ec2.types.import_volume_task_details
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class ConversionTask(TypedDict, closed=True):
    conversion_task_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the conversion task.</p>"""
    expiration_time: NotRequired["capo_ec2.types.string.String"]
    """<p>The time when the task expires. If the upload isn't complete before the expiration time, we automatically cancel the task.</p>"""
    import_instance: NotRequired[
        "capo_ec2.types.import_instance_task_details.ImportInstanceTaskDetails"
    ]
    """<p>If the task is for importing an instance, this contains information about the import instance task.</p>"""
    import_volume: NotRequired[
        "capo_ec2.types.import_volume_task_details.ImportVolumeTaskDetails"
    ]
    """<p>If the task is for importing a volume, this contains information about the import volume task.</p>"""
    state: NotRequired["capo_ec2.types.conversion_task_state.ConversionTaskState"]
    """<p>The state of the conversion task.</p>"""
    status_message: NotRequired["capo_ec2.types.string.String"]
    """<p>The status message related to the conversion task.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Any tags assigned to the task.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ConversionTask:
    out: ConversionTask = {}  # type: ignore[typeddict-item]
    child_conversion_task_id = el.find("conversionTaskId")
    if child_conversion_task_id is not None:
        out["conversion_task_id"] = str(child_conversion_task_id.text or "")
    child_expiration_time = el.find("expirationTime")
    if child_expiration_time is not None:
        out["expiration_time"] = str(child_expiration_time.text or "")
    child_import_instance = el.find("importInstance")
    if child_import_instance is not None:
        import capo_ec2.types.import_instance_task_details

        out["import_instance"] = (
            capo_ec2.types.import_instance_task_details._deserialize_ec2_query(
                child_import_instance
            )
        )
    child_import_volume = el.find("importVolume")
    if child_import_volume is not None:
        import capo_ec2.types.import_volume_task_details

        out["import_volume"] = (
            capo_ec2.types.import_volume_task_details._deserialize_ec2_query(
                child_import_volume
            )
        )
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.conversion_task_state

        out["state"] = capo_ec2.types.conversion_task_state._deserialize_ec2_query(
            child_state
        )
    child_status_message = el.find("statusMessage")
    if child_status_message is not None:
        out["status_message"] = str(child_status_message.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out


def _redact_sensitive(value: ConversionTask) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "import_instance" in value:
        import capo_ec2.types.import_instance_task_details

        out["import_instance"] = (
            capo_ec2.types.import_instance_task_details._redact_sensitive(
                value["import_instance"]
            )
        )
    if "import_volume" in value:
        import capo_ec2.types.import_volume_task_details

        out["import_volume"] = (
            capo_ec2.types.import_volume_task_details._redact_sensitive(
                value["import_volume"]
            )
        )
    return out
