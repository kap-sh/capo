"""Generated from Smithy shape ``com.amazonaws.sesv2#DnsSetupRecordsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.dns_setup_records_outcome
    import capo_sesv2.types.dns_setup_skip_reason


class DnsSetupRecordsResult(TypedDict, closed=True):
    outcome: "capo_sesv2.types.dns_setup_records_outcome.DnsSetupRecordsOutcome"
    """<p>Specifies whether the records for this set are included in the URL.</p>"""
    reason: NotRequired["capo_sesv2.types.dns_setup_skip_reason.DnsSetupSkipReason"]
    """<p>The reason the record set was skipped. This field is present only when <code>Outcome</code> is <code>SKIPPED</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DnsSetupRecordsResult:
    out: DnsSetupRecordsResult = {}  # type: ignore[typeddict-item]
    if data.get("Outcome") is not None:
        import capo_sesv2.types.dns_setup_records_outcome

        out["outcome"] = capo_sesv2.types.dns_setup_records_outcome._deserialize_json(
            data["Outcome"]
        )
    else:
        import typing

        out["outcome"] = typing.cast(
            "capo_sesv2.types.dns_setup_records_outcome.DnsSetupRecordsOutcome", ""
        )
    if data.get("Reason") is not None:
        import capo_sesv2.types.dns_setup_skip_reason

        out["reason"] = capo_sesv2.types.dns_setup_skip_reason._deserialize_json(
            data["Reason"]
        )
    return out
