"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RolloutStage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class RolloutStage(TypedDict, closed=True):
    weight: "int"
    """<p>The percentage of traffic shifted to the new deployment at this stage.</p>"""
    effective_at: NotRequired["datetime.datetime"]
    """<p>The time at which this rollout stage takes effect. The value is in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RolloutStage) -> dict:
    out: dict = {}
    out["Weight"] = value["weight"]
    if "effective_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["EffectiveAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["effective_at"]
        )
    return out


def deserialize_json(data: dict) -> RolloutStage:
    out: RolloutStage = {}  # type: ignore[typeddict-item]
    if data.get("Weight") is not None:
        out["weight"] = data["Weight"]
    else:
        out["weight"] = 0
    if data.get("EffectiveAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["effective_at"] = (
            capo_amplifygen3.types._prelude.timestamp.deserialize_json(
                data["EffectiveAt"]
            )
        )
    return out
