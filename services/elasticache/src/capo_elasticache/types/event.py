"""Generated from Smithy shape ``com.amazonaws.elasticache#Event``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.source_type
    import capo_elasticache.types.string
    import capo_elasticache.types.t_stamp


class Event(TypedDict, closed=True):
    source_identifier: NotRequired["capo_elasticache.types.string.String"]
    """<p>The identifier for the source of the event. For example, if the event occurred at the cluster level, the identifier would be the name of the cluster.</p>"""
    source_type: NotRequired["capo_elasticache.types.source_type.SourceType"]
    """<p>Specifies the origin of this event - a cluster, a parameter group, a security group, etc.</p>"""
    message: NotRequired["capo_elasticache.types.string.String"]
    """<p>The text of the event.</p>"""
    date: NotRequired["capo_elasticache.types.t_stamp.TStamp"]
    """<p>The date and time when the event occurred.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Event:
    out: Event = {}  # type: ignore[typeddict-item]
    child_source_identifier = el.find("SourceIdentifier")
    if child_source_identifier is not None:
        out["source_identifier"] = str(child_source_identifier.text or "")
    child_source_type = el.find("SourceType")
    if child_source_type is not None:
        import capo_elasticache.types.source_type

        out["source_type"] = capo_elasticache.types.source_type._deserialize_query(
            child_source_type
        )
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    child_date = el.find("Date")
    if child_date is not None:
        import capo_elasticache.types.t_stamp

        out["date"] = capo_elasticache.types.t_stamp._deserialize_query(child_date)
    return out
