"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#Filter``."""

from typing_extensions import NotRequired, TypedDict


class Filter(TypedDict, closed=True):
    attribute: NotRequired["str"]
    """<p>The name of an attribute to use as a filter.</p>"""
    operation: NotRequired["str"]
    """<p>The type of search (For example, eq, geq, leq)</p>"""
    value: NotRequired["str"]
    """<p>Value of the filter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Filter) -> dict:
    out: dict = {}
    if "attribute" in value:
        out["Attribute"] = value["attribute"]
    if "operation" in value:
        out["Operation"] = value["operation"]
    if "value" in value:
        out["Value"] = value["value"]
    return out
