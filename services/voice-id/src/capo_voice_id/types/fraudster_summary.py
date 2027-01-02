"""Generated from Smithy shape ``com.amazonaws.voiceid#FraudsterSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_voice_id.types.domain_id
    import capo_voice_id.types.generated_fraudster_id
    import capo_voice_id.types.response_watchlist_ids
    import capo_voice_id.types.timestamp


class FraudsterSummary(TypedDict, closed=True):
    domain_id: NotRequired["capo_voice_id.types.domain_id.DomainId"]
    """<p>The identifier of the domain that contains the fraudster summary.</p>"""
    generated_fraudster_id: NotRequired[
        "capo_voice_id.types.generated_fraudster_id.GeneratedFraudsterId"
    ]
    """<p>The service-generated identifier for the fraudster.</p>"""
    created_at: NotRequired["capo_voice_id.types.timestamp.Timestamp"]
    """<p>The timestamp of when the fraudster summary was created.</p>"""
    watchlist_ids: NotRequired[
        "capo_voice_id.types.response_watchlist_ids.ResponseWatchlistIds"
    ]
    """<p>The identifier of the watchlists the fraudster is a part of.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> FraudsterSummary:
    out: FraudsterSummary = {}  # type: ignore[typeddict-item]
    if data.get("DomainId") is not None:
        out["domain_id"] = data["DomainId"]
    if data.get("GeneratedFraudsterId") is not None:
        out["generated_fraudster_id"] = data["GeneratedFraudsterId"]
    if data.get("CreatedAt") is not None:
        import capo_voice_id.types.timestamp

        out["created_at"] = capo_voice_id.types.timestamp._deserialize_aws_json_1_0(
            data["CreatedAt"]
        )
    if data.get("WatchlistIds") is not None:
        import capo_voice_id.types.response_watchlist_ids

        out["watchlist_ids"] = (
            capo_voice_id.types.response_watchlist_ids._deserialize_aws_json_1_0(
                data["WatchlistIds"]
            )
        )
    return out
