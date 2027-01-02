"""Generated from Smithy shape ``com.amazonaws.guardduty#AnomalyObject``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.observations
    import capo_guardduty.types.profile_subtype
    import capo_guardduty.types.profile_type


class AnomalyObject(TypedDict, closed=True):
    profile_type: NotRequired["capo_guardduty.types.profile_type.ProfileType"]
    """<p>The type of behavior of the profile.</p>"""
    profile_subtype: NotRequired["capo_guardduty.types.profile_subtype.ProfileSubtype"]
    """<p>The frequency of the anomaly.</p>"""
    observations: NotRequired["capo_guardduty.types.observations.Observations"]
    """<p>The recorded value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnomalyObject:
    out: AnomalyObject = {}  # type: ignore[typeddict-item]
    if data.get("profileType") is not None:
        import capo_guardduty.types.profile_type

        out["profile_type"] = capo_guardduty.types.profile_type._deserialize_json(
            data["profileType"]
        )
    if data.get("profileSubtype") is not None:
        import capo_guardduty.types.profile_subtype

        out["profile_subtype"] = capo_guardduty.types.profile_subtype._deserialize_json(
            data["profileSubtype"]
        )
    if data.get("observations") is not None:
        import capo_guardduty.types.observations

        out["observations"] = capo_guardduty.types.observations._deserialize_json(
            data["observations"]
        )
    return out
