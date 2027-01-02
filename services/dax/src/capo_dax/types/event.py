"""Generated from Smithy shape ``com.amazonaws.dax#Event``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.source_type
    import capo_dax.types.string
    import capo_dax.types.t_stamp


class Event(TypedDict, closed=True):
    source_name: NotRequired["capo_dax.types.string.String"]
    """<p>The source of the event. For example, if the event occurred at the node level, the source would be the node ID.</p>"""
    source_type: NotRequired["capo_dax.types.source_type.SourceType"]
    """<p>Specifies the origin of this event - a cluster, a parameter group, a node ID, etc.</p>"""
    message: NotRequired["capo_dax.types.string.String"]
    """<p>A user-defined message associated with the event.</p>"""
    date: NotRequired["capo_dax.types.t_stamp.TStamp"]
    """<p>The date and time when the event occurred.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Event:
    out: Event = {}  # type: ignore[typeddict-item]
    if data.get("SourceName") is not None:
        out["source_name"] = data["SourceName"]
    if data.get("SourceType") is not None:
        import capo_dax.types.source_type

        out["source_type"] = capo_dax.types.source_type._deserialize_aws_json_1_1(
            data["SourceType"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Date") is not None:
        import capo_dax.types.t_stamp

        out["date"] = capo_dax.types.t_stamp._deserialize_aws_json_1_1(data["Date"])
    return out
