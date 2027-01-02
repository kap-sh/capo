"""Generated from Smithy shape ``com.amazonaws.inspector2#CoverageNumberFilter``."""

from typing_extensions import NotRequired, TypedDict


class CoverageNumberFilter(TypedDict, closed=True):
    upper_inclusive: NotRequired["int"]
    """<p>The upper inclusive for the coverage number.&gt;</p>"""
    lower_inclusive: NotRequired["int"]
    """<p>The lower inclusive for the coverage number.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CoverageNumberFilter) -> dict:
    out: dict = {}
    if "upper_inclusive" in value:
        out["upperInclusive"] = value["upper_inclusive"]
    if "lower_inclusive" in value:
        out["lowerInclusive"] = value["lower_inclusive"]
    return out
