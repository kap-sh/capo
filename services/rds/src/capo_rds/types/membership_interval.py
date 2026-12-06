"""Generated from Smithy shape ``com.amazonaws.rds#MembershipInterval``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.t_stamp


class MembershipInterval(TypedDict, closed=True):
    start: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The time when the DB cluster joined the DB cluster group.</p>"""
    end: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The time when the DB cluster left the DB cluster group. This element is absent if the DB cluster is still a member.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: MembershipInterval, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "start" in value:
        import capo_rds.types.t_stamp

        capo_rds.types.t_stamp.serialize_query(
            value["start"], pairs, f"{key_prefix}Start"
        )
    if "end" in value:
        import capo_rds.types.t_stamp

        capo_rds.types.t_stamp.serialize_query(value["end"], pairs, f"{key_prefix}End")


def deserialize_query(el: Element) -> MembershipInterval:
    out: MembershipInterval = {}  # type: ignore[typeddict-item]
    child_start = el.find("Start")
    if child_start is not None:
        import capo_rds.types.t_stamp

        out["start"] = capo_rds.types.t_stamp.deserialize_query(child_start)
    child_end = el.find("End")
    if child_end is not None:
        import capo_rds.types.t_stamp

        out["end"] = capo_rds.types.t_stamp.deserialize_query(child_end)
    return out
