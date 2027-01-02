"""Generated from Smithy shape ``com.amazonaws.pi#ResponsePartitionKey``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pi.types.dimension_map


class ResponsePartitionKey(TypedDict, closed=True):
    dimensions: "capo_pi.types.dimension_map.DimensionMap"
    """<p>A dimension map that contains the dimensions for this partition.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResponsePartitionKey:
    out: ResponsePartitionKey = {}  # type: ignore[typeddict-item]
    if data.get("Dimensions") is not None:
        import capo_pi.types.dimension_map

        out["dimensions"] = capo_pi.types.dimension_map._deserialize_aws_json_1_1(
            data["Dimensions"]
        )
    else:
        out["dimensions"] = {}
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ResponsePartitionKey:
    out: ResponsePartitionKey = {}  # type: ignore[typeddict-item]
    if data.get("Dimensions") is not None:
        import capo_pi.types.dimension_map

        out["dimensions"] = capo_pi.types.dimension_map._deserialize_cbor(
            data["Dimensions"]
        )
    else:
        out["dimensions"] = {}
    return out
