"""Generated from Smithy shape ``com.amazonaws.acm#TimestampRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.t_stamp


class TimestampRange(TypedDict, closed=True):
    start: NotRequired["capo_acm.types.t_stamp.TStamp"]
    """<p>The start of the time range. This value is inclusive.</p>"""
    end: NotRequired["capo_acm.types.t_stamp.TStamp"]
    """<p>The end of the time range. This value is inclusive.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TimestampRange) -> dict:
    out: dict = {}
    if "start" in value:
        import capo_acm.types.t_stamp

        out["Start"] = capo_acm.types.t_stamp._serialize_aws_json_1_1(value["start"])
    if "end" in value:
        import capo_acm.types.t_stamp

        out["End"] = capo_acm.types.t_stamp._serialize_aws_json_1_1(value["end"])
    return out
