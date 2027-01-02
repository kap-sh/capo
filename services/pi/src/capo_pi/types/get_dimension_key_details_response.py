"""Generated from Smithy shape ``com.amazonaws.pi#GetDimensionKeyDetailsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pi.types.dimension_key_detail_list


class GetDimensionKeyDetailsResponse(TypedDict, closed=True):
    dimensions: NotRequired[
        "capo_pi.types.dimension_key_detail_list.DimensionKeyDetailList"
    ]
    """<p>The details for the requested dimensions.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDimensionKeyDetailsResponse:
    out: GetDimensionKeyDetailsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Dimensions") is not None:
        import capo_pi.types.dimension_key_detail_list

        out["dimensions"] = (
            capo_pi.types.dimension_key_detail_list._deserialize_aws_json_1_1(
                data["Dimensions"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetDimensionKeyDetailsResponse:
    out: GetDimensionKeyDetailsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Dimensions") is not None:
        import capo_pi.types.dimension_key_detail_list

        out["dimensions"] = capo_pi.types.dimension_key_detail_list._deserialize_cbor(
            data["Dimensions"]
        )
    return out
