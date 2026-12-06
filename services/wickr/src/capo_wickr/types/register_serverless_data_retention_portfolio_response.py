"""Generated from Smithy shape ``com.amazonaws.wickr#RegisterServerlessDataRetentionPortfolioResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string


class RegisterServerlessDataRetentionPortfolioResponse(TypedDict, closed=True):
    portfolio_id: "capo_wickr.types.generic_string.GenericString"
    """<p>The ID of the Service Catalog portfolio associated with the network.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RegisterServerlessDataRetentionPortfolioResponse) -> dict:
    out: dict = {}
    out["portfolioId"] = value["portfolio_id"]
    return out


def deserialize_json(data: dict) -> RegisterServerlessDataRetentionPortfolioResponse:
    out: RegisterServerlessDataRetentionPortfolioResponse = {}  # type: ignore[typeddict-item]
    if data.get("portfolioId") is not None:
        out["portfolio_id"] = data["portfolioId"]
    else:
        out["portfolio_id"] = ""
    return out
