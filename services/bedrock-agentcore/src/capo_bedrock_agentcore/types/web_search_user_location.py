"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#WebSearchUserLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.web_search_country_code


class WebSearchUserLocation(TypedDict, closed=True):
    country: NotRequired[
        "capo_bedrock_agentcore.types.web_search_country_code.WebSearchCountryCode"
    ]
    """<p>The two-letter ISO 3166-1 alpha-2 country code. The code is case-insensitive.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: WebSearchUserLocation) -> dict:
    out: dict = {}
    if "country" in value:
        out["country"] = value["country"]
    return out


def deserialize_json(data: dict) -> WebSearchUserLocation:
    out: WebSearchUserLocation = {}  # type: ignore[typeddict-item]
    if data.get("country") is not None:
        out["country"] = data["country"]
    return out
