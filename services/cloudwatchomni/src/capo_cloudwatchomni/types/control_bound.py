"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ControlBound``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.delta_mode


class ControlBound(TypedDict, closed=True):
    min_delta: "float"
    """The least acceptable change, where positive is always better. For example, -0.02 allows at most 0.02 worse, 0 requires no worse, and 0.01 requires at least 0.01 better."""
    mode: "capo_cloudwatchomni.types.delta_mode.DeltaMode"
    """Whether minDelta is an absolute change or a change relative to the control's value."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ControlBound) -> dict:
    out: dict = {}
    out["minDelta"] = value["min_delta"]
    import capo_cloudwatchomni.types.delta_mode

    out["mode"] = capo_cloudwatchomni.types.delta_mode._serialize_cbor(value["mode"])
    return out


def _deserialize_cbor(data: dict) -> ControlBound:
    out: ControlBound = {}  # type: ignore[typeddict-item]
    if data.get("minDelta") is not None:
        out["min_delta"] = float(data["minDelta"])
    else:
        out["min_delta"] = 0.0
    if data.get("mode") is not None:
        import capo_cloudwatchomni.types.delta_mode

        out["mode"] = capo_cloudwatchomni.types.delta_mode._deserialize_cbor(
            data["mode"]
        )
    else:
        import typing

        out["mode"] = typing.cast("capo_cloudwatchomni.types.delta_mode.DeltaMode", "")
    return out
