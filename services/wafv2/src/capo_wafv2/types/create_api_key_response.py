"""Generated from Smithy shape ``com.amazonaws.wafv2#CreateAPIKeyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.api_key


class CreateAPIKeyResponse(TypedDict, closed=True):
    api_key: NotRequired["capo_wafv2.types.api_key.APIKey"]
    """<p>The generated, encrypted API key. You can copy this for use in your JavaScript CAPTCHA integration. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateAPIKeyResponse:
    out: CreateAPIKeyResponse = {}  # type: ignore[typeddict-item]
    if data.get("APIKey") is not None:
        out["api_key"] = data["APIKey"]
    return out
