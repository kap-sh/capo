"""Generated from Smithy shape ``com.amazonaws.wickr#RegisterServerlessDataRetentionPortfolioRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.network_id


class RegisterServerlessDataRetentionPortfolioRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network to register for serverless data retention.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RegisterServerlessDataRetentionPortfolioRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> RegisterServerlessDataRetentionPortfolioRequest:
    out: RegisterServerlessDataRetentionPortfolioRequest = {}  # type: ignore[typeddict-item]
    return out
