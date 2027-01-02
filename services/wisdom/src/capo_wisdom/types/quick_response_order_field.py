"""Generated from Smithy shape ``com.amazonaws.wisdom#QuickResponseOrderField``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wisdom.types.non_empty_string
    import capo_wisdom.types.order


class QuickResponseOrderField(TypedDict, closed=True):
    name: "capo_wisdom.types.non_empty_string.NonEmptyString"
    """<p>The name of the attribute to order the quick response query results by.</p>"""
    order: NotRequired["capo_wisdom.types.order.Order"]
    """<p>The order at which the quick responses are sorted by.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: QuickResponseOrderField) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "order" in value:
        out["order"] = value["order"]
    return out
