"""Generated from Smithy shape ``com.amazonaws.appconfig#TreatmentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.description
    import capo_appconfig.types.flag_value
    import capo_appconfig.types.weight


class TreatmentInput(TypedDict, closed=True):
    weight: "capo_appconfig.types.weight.Weight"
    """<p>The traffic allocation weight for this treatment.</p>"""
    description: NotRequired["capo_appconfig.types.description.Description"]
    """<p>A description of the treatment.</p>"""
    flag_value: "capo_appconfig.types.flag_value.FlagValue"
    """<p>The feature flag value to serve to users assigned to this treatment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TreatmentInput) -> dict:
    out: dict = {}
    out["Weight"] = (
        "NaN"
        if value.get("weight", 0) != value.get("weight", 0)
        else "Infinity"
        if value.get("weight", 0) == float("inf")
        else "-Infinity"
        if value.get("weight", 0) == float("-inf")
        else value.get("weight", 0)
    )
    if "description" in value:
        out["Description"] = value["description"]
    import capo_appconfig.types.flag_value

    out["FlagValue"] = capo_appconfig.types.flag_value._serialize_json(
        value["flag_value"]
    )
    return out
