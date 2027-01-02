"""Generated from Smithy shape ``com.amazonaws.snowball#CreateLongTermPricingResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snowball.types.long_term_pricing_id


class CreateLongTermPricingResult(TypedDict, closed=True):
    long_term_pricing_id: NotRequired[
        "capo_snowball.types.long_term_pricing_id.LongTermPricingId"
    ]
    """<p>The ID of the long-term pricing type for the device.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateLongTermPricingResult:
    out: CreateLongTermPricingResult = {}  # type: ignore[typeddict-item]
    if data.get("LongTermPricingId") is not None:
        out["long_term_pricing_id"] = data["LongTermPricingId"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateLongTermPricingResult:
    out: CreateLongTermPricingResult = {}  # type: ignore[typeddict-item]
    if data.get("LongTermPricingId") is not None:
        out["long_term_pricing_id"] = data["LongTermPricingId"]
    return out
