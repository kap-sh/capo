"""Generated from Smithy shape ``com.amazonaws.s3control#S3Retention``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.s3_object_lock_retention_event_hold
    import capo_s3_control.types.s3_object_lock_retention_event_hold_duration
    import capo_s3_control.types.s3_object_lock_retention_mode
    import capo_s3_control.types.time_stamp


class S3Retention(TypedDict, closed=True):
    retain_until_date: NotRequired["capo_s3_control.types.time_stamp.TimeStamp"]
    """<p>The date when the applied Object Lock retention will expire on all objects set by the Batch Operations job.</p>"""
    mode: NotRequired[
        "capo_s3_control.types.s3_object_lock_retention_mode.S3ObjectLockRetentionMode"
    ]
    """<p>The Object Lock retention mode to be applied to all objects in the Batch Operations job.</p>"""
    event_hold: NotRequired[
        "capo_s3_control.types.s3_object_lock_retention_event_hold.S3ObjectLockRetentionEventHold"
    ]
    """<p>The event hold status to be applied to all objects in the Batch Operations job. Set to <code>ON</code> to enable an event hold or <code>OFF</code> to disable it.</p>"""
    event_hold_duration: NotRequired[
        "capo_s3_control.types.s3_object_lock_retention_event_hold_duration.S3ObjectLockRetentionEventHoldDuration"
    ]
    """<p>The event hold duration to be applied to all objects in the Batch Operations job. The duration specifies how long the object remains protected after the event hold is released.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: S3Retention, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "retain_until_date" in value:
        import capo_s3_control.types.time_stamp

        capo_s3_control.types.time_stamp._serialize_xml(
            value["retain_until_date"], el, "RetainUntilDate"
        )
    if "mode" in value:
        import capo_s3_control.types.s3_object_lock_retention_mode

        capo_s3_control.types.s3_object_lock_retention_mode._serialize_xml(
            value["mode"], el, "Mode"
        )
    if "event_hold" in value:
        import capo_s3_control.types.s3_object_lock_retention_event_hold

        capo_s3_control.types.s3_object_lock_retention_event_hold._serialize_xml(
            value["event_hold"], el, "EventHold"
        )
    if "event_hold_duration" in value:
        import capo_s3_control.types.s3_object_lock_retention_event_hold_duration

        capo_s3_control.types.s3_object_lock_retention_event_hold_duration._serialize_xml(
            value["event_hold_duration"], el, "EventHoldDuration"
        )


def _deserialize_xml(el: Element) -> S3Retention:
    out: S3Retention = {}  # type: ignore[typeddict-item]
    child_retain_until_date = el.find("RetainUntilDate")
    if child_retain_until_date is not None:
        import capo_s3_control.types.time_stamp

        out["retain_until_date"] = capo_s3_control.types.time_stamp._deserialize_xml(
            child_retain_until_date
        )
    child_mode = el.find("Mode")
    if child_mode is not None:
        import capo_s3_control.types.s3_object_lock_retention_mode

        out["mode"] = (
            capo_s3_control.types.s3_object_lock_retention_mode._deserialize_xml(
                child_mode
            )
        )
    child_event_hold = el.find("EventHold")
    if child_event_hold is not None:
        import capo_s3_control.types.s3_object_lock_retention_event_hold

        out["event_hold"] = (
            capo_s3_control.types.s3_object_lock_retention_event_hold._deserialize_xml(
                child_event_hold
            )
        )
    child_event_hold_duration = el.find("EventHoldDuration")
    if child_event_hold_duration is not None:
        import capo_s3_control.types.s3_object_lock_retention_event_hold_duration

        out["event_hold_duration"] = (
            capo_s3_control.types.s3_object_lock_retention_event_hold_duration._deserialize_xml(
                child_event_hold_duration
            )
        )
    return out
