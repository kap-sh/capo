"""Generated from Smithy shape ``com.amazonaws.lambdaweb#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda_web.types.filter_value_list


class Filter(TypedDict, closed=True):
    name: "str"
    """<p>The name of the filter field.</p>"""
    values: "capo_lambda_web.types.filter_value_list.FilterValueList"
    """<p>The values to match for the filter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Filter) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_lambda_web.types.filter_value_list

    out["values"] = capo_lambda_web.types.filter_value_list._serialize_json(
        value["values"]
    )
    return out
