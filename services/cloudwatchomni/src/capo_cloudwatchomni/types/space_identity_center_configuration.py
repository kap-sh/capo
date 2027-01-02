"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SpaceIdentityCenterConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.region_name


class SpaceIdentityCenterConfiguration(TypedDict, closed=True):
    region: "capo_cloudwatchomni.types.region_name.RegionName"
    """The Region where this space sends Identity Center requests."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SpaceIdentityCenterConfiguration) -> dict:
    out: dict = {}
    out["region"] = value["region"]
    return out


def _deserialize_cbor(data: dict) -> SpaceIdentityCenterConfiguration:
    out: SpaceIdentityCenterConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("region") is not None:
        out["region"] = data["region"]
    else:
        out["region"] = ""
    return out
