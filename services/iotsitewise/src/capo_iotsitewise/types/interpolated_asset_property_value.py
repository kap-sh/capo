"""Generated from Smithy shape ``com.amazonaws.iotsitewise#InterpolatedAssetPropertyValue``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iotsitewise.errors import DeserializationError

if TYPE_CHECKING:
    import capo_iotsitewise.types.time_in_nanos
    import capo_iotsitewise.types.variant


class InterpolatedAssetPropertyValue(TypedDict, closed=True):
    timestamp: "capo_iotsitewise.types.time_in_nanos.TimeInNanos"
    value: "capo_iotsitewise.types.variant.Variant"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InterpolatedAssetPropertyValue:
    out: InterpolatedAssetPropertyValue = {}  # type: ignore[typeddict-item]
    if data.get("timestamp") is not None:
        import capo_iotsitewise.types.time_in_nanos

        out["timestamp"] = capo_iotsitewise.types.time_in_nanos._deserialize_json(
            data["timestamp"]
        )
    else:
        raise DeserializationError("InterpolatedAssetPropertyValue.timestamp required")
    if data.get("value") is not None:
        import capo_iotsitewise.types.variant

        out["value"] = capo_iotsitewise.types.variant._deserialize_json(data["value"])
    else:
        raise DeserializationError("InterpolatedAssetPropertyValue.value required")
    return out
