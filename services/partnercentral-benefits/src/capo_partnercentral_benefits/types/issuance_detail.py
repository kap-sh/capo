"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#IssuanceDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.monetary_value
    import capo_partnercentral_benefits.types.timestamp


class IssuanceDetail(TypedDict, closed=True):
    issuance_id: NotRequired["str"]
    """<p>The unique identifier for this specific issuance.</p>"""
    issuance_amount: NotRequired[
        "capo_partnercentral_benefits.types.monetary_value.MonetaryValue"
    ]
    """<p>The monetary amount or value that was issued in this specific issuance.</p>"""
    issued_at: NotRequired["capo_partnercentral_benefits.types.timestamp.Timestamp"]
    """<p>The timestamp when this specific issuance was processed.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> IssuanceDetail:
    out: IssuanceDetail = {}  # type: ignore[typeddict-item]
    if data.get("IssuanceId") is not None:
        out["issuance_id"] = data["IssuanceId"]
    if data.get("IssuanceAmount") is not None:
        import capo_partnercentral_benefits.types.monetary_value

        out["issuance_amount"] = (
            capo_partnercentral_benefits.types.monetary_value._deserialize_aws_json_1_0(
                data["IssuanceAmount"]
            )
        )
    if data.get("IssuedAt") is not None:
        import capo_partnercentral_benefits.types.timestamp

        out["issued_at"] = (
            capo_partnercentral_benefits.types.timestamp._deserialize_aws_json_1_0(
                data["IssuedAt"]
            )
        )
    return out
