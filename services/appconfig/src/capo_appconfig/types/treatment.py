"""Generated from Smithy shape ``com.amazonaws.appconfig#Treatment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appconfig.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appconfig.types.description
    import capo_appconfig.types.flag_value
    import capo_appconfig.types.treatment_key
    import capo_appconfig.types.weight


class Treatment(TypedDict, closed=True):
    key: NotRequired["capo_appconfig.types.treatment_key.TreatmentKey"]
    """<p>The unique key that identifies this treatment.</p>"""
    weight: "capo_appconfig.types.weight.Weight"
    """<p>The traffic allocation weight for this treatment.</p>"""
    description: NotRequired["capo_appconfig.types.description.Description"]
    """<p>A description of the treatment.</p>"""
    flag_value: "capo_appconfig.types.flag_value.FlagValue"
    """<p>The feature flag value served to users assigned to this treatment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Treatment:
    out: Treatment = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Weight") is not None:
        out["weight"] = float(data["Weight"])
    else:
        out["weight"] = 0
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("FlagValue") is not None:
        import capo_appconfig.types.flag_value

        out["flag_value"] = capo_appconfig.types.flag_value._deserialize_json(
            data["FlagValue"]
        )
    else:
        raise DeserializationError("Treatment.flag_value required")
    return out
