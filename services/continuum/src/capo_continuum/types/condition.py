"""Generated from Smithy shape ``com.amazonaws.continuum#Condition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.condition_value
    import capo_continuum.types.operator
    import capo_continuum.types.signal


class Condition(TypedDict, closed=True):
    signal: "capo_continuum.types.signal.Signal"
    """<p>The package attribute that the condition tests.</p>"""
    operator: "capo_continuum.types.operator.Operator"
    """<p>How the signal is compared with the value.</p>"""
    value: NotRequired["capo_continuum.types.condition_value.ConditionValue"]
    """<p>The value to compare the signal with. Omit it for the PRESENT operator, which takes no value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Condition) -> dict:
    out: dict = {}
    import capo_continuum.types.signal

    out["signal"] = capo_continuum.types.signal._serialize_json(value["signal"])
    import capo_continuum.types.operator

    out["operator"] = capo_continuum.types.operator._serialize_json(value["operator"])
    if "value" in value:
        import capo_continuum.types.condition_value

        out["value"] = capo_continuum.types.condition_value._serialize_json(
            value["value"]
        )
    return out


def _deserialize_json(data: dict) -> Condition:
    out: Condition = {}  # type: ignore[typeddict-item]
    if data.get("signal") is not None:
        import capo_continuum.types.signal

        out["signal"] = capo_continuum.types.signal._deserialize_json(data["signal"])
    else:
        import typing

        out["signal"] = typing.cast("capo_continuum.types.signal.Signal", "")
    if data.get("operator") is not None:
        import capo_continuum.types.operator

        out["operator"] = capo_continuum.types.operator._deserialize_json(
            data["operator"]
        )
    else:
        import typing

        out["operator"] = typing.cast("capo_continuum.types.operator.Operator", "")
    if data.get("value") is not None:
        import capo_continuum.types.condition_value

        out["value"] = capo_continuum.types.condition_value._deserialize_json(
            data["value"]
        )
    return out
