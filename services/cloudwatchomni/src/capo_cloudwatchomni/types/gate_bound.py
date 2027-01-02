"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#GateBound``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError, SerializationError
from capo_cloudwatchomni.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.control_bound


class GateBoundMinMember(TypedDict, closed=True):
    min: "float"


class GateBoundMaxMember(TypedDict, closed=True):
    max: "float"


class GateBoundVsControlMember(TypedDict, closed=True):
    vsControl: "capo_cloudwatchomni.types.control_bound.ControlBound"


GateBound: TypeAlias = (
    GateBoundMinMember
    | GateBoundMaxMember
    | GateBoundVsControlMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GateBound) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"GateBound: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "min" in value:
        return {"min": value["min"]}
    elif "max" in value:
        return {"max": value["max"]}
    elif "vsControl" in value:
        import capo_cloudwatchomni.types.control_bound

        return {
            "vsControl": capo_cloudwatchomni.types.control_bound._serialize_cbor(
                value["vsControl"]
            )
        }
    else:
        raise SerializationError("GateBound: no variant present")


def _deserialize_cbor(data: dict) -> GateBound:
    if data.get("min") is not None:
        return {"min": float(data["min"])}
    elif data.get("max") is not None:
        return {"max": float(data["max"])}
    elif data.get("vsControl") is not None:
        import capo_cloudwatchomni.types.control_bound

        return {
            "vsControl": capo_cloudwatchomni.types.control_bound._deserialize_cbor(
                data["vsControl"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("GateBound: no recognized variant key")
