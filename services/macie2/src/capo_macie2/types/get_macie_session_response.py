"""Generated from Smithy shape ``com.amazonaws.macie2#GetMacieSessionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.__timestamp_iso8601
    import capo_macie2.types.finding_publishing_frequency
    import capo_macie2.types.macie_status


class GetMacieSessionResponse(TypedDict, closed=True):
    created_at: NotRequired["capo_macie2.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The date and time, in UTC and extended ISO 8601 format, when the Amazon Macie account was created.</p>"""
    finding_publishing_frequency: NotRequired[
        "capo_macie2.types.finding_publishing_frequency.FindingPublishingFrequency"
    ]
    """<p>The frequency with which Amazon Macie publishes updates to policy findings for the account. This includes publishing updates to Security Hub and Amazon EventBridge (formerly Amazon CloudWatch Events).</p>"""
    service_role: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the service-linked role that allows Amazon Macie to monitor and analyze data in Amazon Web Services resources for the account.</p>"""
    status: NotRequired["capo_macie2.types.macie_status.MacieStatus"]
    """<p>The current status of the Amazon Macie account. Possible values are: PAUSED, the account is enabled but all Macie activities are suspended (paused) for the account; and, ENABLED, the account is enabled and all Macie activities are enabled for the account.</p>"""
    updated_at: NotRequired["capo_macie2.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The date and time, in UTC and extended ISO 8601 format, of the most recent change to the status or configuration settings for the Amazon Macie account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMacieSessionResponse:
    out: GetMacieSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("createdAt") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["created_at"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["createdAt"]
        )
    if data.get("findingPublishingFrequency") is not None:
        import capo_macie2.types.finding_publishing_frequency

        out["finding_publishing_frequency"] = (
            capo_macie2.types.finding_publishing_frequency._deserialize_json(
                data["findingPublishingFrequency"]
            )
        )
    if data.get("serviceRole") is not None:
        out["service_role"] = data["serviceRole"]
    if data.get("status") is not None:
        import capo_macie2.types.macie_status

        out["status"] = capo_macie2.types.macie_status._deserialize_json(data["status"])
    if data.get("updatedAt") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["updated_at"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["updatedAt"]
        )
    return out
