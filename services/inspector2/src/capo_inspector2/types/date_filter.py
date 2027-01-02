"""Generated from Smithy shape ``com.amazonaws.inspector2#DateFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class DateFilter(TypedDict, closed=True):
    start_inclusive: NotRequired["datetime.datetime"]
    """<p>A timestamp representing the start of the time period filtered on.</p>"""
    end_inclusive: NotRequired["datetime.datetime"]
    """<p>A timestamp representing the end of the time period filtered on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DateFilter) -> dict:
    out: dict = {}
    if "start_inclusive" in value:
        import capo_inspector2.types._prelude.timestamp

        out["startInclusive"] = (
            capo_inspector2.types._prelude.timestamp._serialize_json(
                value["start_inclusive"]
            )
        )
    if "end_inclusive" in value:
        import capo_inspector2.types._prelude.timestamp

        out["endInclusive"] = capo_inspector2.types._prelude.timestamp._serialize_json(
            value["end_inclusive"]
        )
    return out


def _deserialize_json(data: dict) -> DateFilter:
    out: DateFilter = {}  # type: ignore[typeddict-item]
    if data.get("startInclusive") is not None:
        import capo_inspector2.types._prelude.timestamp

        out["start_inclusive"] = (
            capo_inspector2.types._prelude.timestamp._deserialize_json(
                data["startInclusive"]
            )
        )
    if data.get("endInclusive") is not None:
        import capo_inspector2.types._prelude.timestamp

        out["end_inclusive"] = (
            capo_inspector2.types._prelude.timestamp._deserialize_json(
                data["endInclusive"]
            )
        )
    return out
