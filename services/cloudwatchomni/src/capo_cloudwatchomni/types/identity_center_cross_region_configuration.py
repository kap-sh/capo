"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IdentityCenterCrossRegionConfiguration``."""

from typing_extensions import TypedDict


class IdentityCenterCrossRegionConfiguration(TypedDict, closed=True):
    enabled: "bool"
    """Whether Spaces in this domain may use Identity Center in a different Region."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IdentityCenterCrossRegionConfiguration) -> dict:
    out: dict = {}
    out["enabled"] = value["enabled"]
    return out


def _deserialize_cbor(data: dict) -> IdentityCenterCrossRegionConfiguration:
    out: IdentityCenterCrossRegionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    else:
        out["enabled"] = False
    return out
