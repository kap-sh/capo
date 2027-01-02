"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SliPeriodCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.comparator


class SliPeriodCondition(TypedDict, closed=True):
    comparator: "capo_cloudwatchomni.types.comparator.Comparator"
    """The comparison applied to the period's value."""
    threshold: "float"
    """The value the period's result is compared against."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SliPeriodCondition) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.comparator

    out["comparator"] = capo_cloudwatchomni.types.comparator._serialize_cbor(
        value["comparator"]
    )
    out["threshold"] = value["threshold"]
    return out


def _deserialize_cbor(data: dict) -> SliPeriodCondition:
    out: SliPeriodCondition = {}  # type: ignore[typeddict-item]
    if data.get("comparator") is not None:
        import capo_cloudwatchomni.types.comparator

        out["comparator"] = capo_cloudwatchomni.types.comparator._deserialize_cbor(
            data["comparator"]
        )
    else:
        import typing

        out["comparator"] = typing.cast(
            "capo_cloudwatchomni.types.comparator.Comparator", ""
        )
    if data.get("threshold") is not None:
        out["threshold"] = float(data["threshold"])
    else:
        out["threshold"] = 0.0
    return out
