"""Generated from Smithy shape ``com.amazonaws.inspector2#StatusCounts``."""

from typing_extensions import NotRequired, TypedDict


class StatusCounts(TypedDict, closed=True):
    failed: NotRequired["int"]
    """<p>The number of checks that failed.</p>"""
    skipped: NotRequired["int"]
    """<p>The number of checks that were skipped.</p>"""
    passed: NotRequired["int"]
    """<p>The number of checks that passed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StatusCounts:
    out: StatusCounts = {}  # type: ignore[typeddict-item]
    if data.get("failed") is not None:
        out["failed"] = data["failed"]
    if data.get("skipped") is not None:
        out["skipped"] = data["skipped"]
    if data.get("passed") is not None:
        out["passed"] = data["passed"]
    return out
