"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.filter_values


class Filter(TypedDict, closed=True):
    key: "str"
    """<p>The key for the filter.</p>"""
    values: "capo_ssm_quicksetup.types.filter_values.FilterValues"
    """<p>The values for the filter keys.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Filter) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    import capo_ssm_quicksetup.types.filter_values

    out["Values"] = capo_ssm_quicksetup.types.filter_values._serialize_json(
        value["values"]
    )
    return out
