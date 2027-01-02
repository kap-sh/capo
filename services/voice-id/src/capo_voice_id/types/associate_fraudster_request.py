"""Generated from Smithy shape ``com.amazonaws.voiceid#AssociateFraudsterRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_voice_id.types.domain_id
    import capo_voice_id.types.fraudster_id
    import capo_voice_id.types.watchlist_id


class AssociateFraudsterRequest(TypedDict, closed=True):
    domain_id: "capo_voice_id.types.domain_id.DomainId"
    """<p>The identifier of the domain that contains the fraudster.</p>"""
    watchlist_id: "capo_voice_id.types.watchlist_id.WatchlistId"
    """<p>The identifier of the watchlist you want to associate with the fraudster.</p>"""
    fraudster_id: "capo_voice_id.types.fraudster_id.FraudsterId"
    """<p>The identifier of the fraudster to be associated with the watchlist.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AssociateFraudsterRequest) -> dict:
    out: dict = {}
    out["DomainId"] = value["domain_id"]
    out["WatchlistId"] = value["watchlist_id"]
    out["FraudsterId"] = value["fraudster_id"]
    return out


def _redact_sensitive(value: AssociateFraudsterRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "fraudster_id" in value:
        out["fraudster_id"] = "*** Sensitive Data Redacted ***"
    return out
