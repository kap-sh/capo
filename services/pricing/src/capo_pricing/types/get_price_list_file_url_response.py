"""Generated from Smithy shape ``com.amazonaws.pricing#GetPriceListFileUrlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pricing.types.string


class GetPriceListFileUrlResponse(TypedDict, closed=True):
    url: NotRequired["capo_pricing.types.string.String"]
    """<p>The URL to download your Price List file from. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetPriceListFileUrlResponse:
    out: GetPriceListFileUrlResponse = {}  # type: ignore[typeddict-item]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    return out
