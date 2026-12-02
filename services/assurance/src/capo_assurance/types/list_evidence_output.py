"""Generated from Smithy shape ``com.amazonaws.assurance#ListEvidenceOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.evidence_summary_list
    import capo_assurance.types.pagination_token


class ListEvidenceOutput(TypedDict, closed=True):
    evidence: "capo_assurance.types.evidence_summary_list.EvidenceSummaryList"
    """<p>The list of evidence summaries returned.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListEvidenceOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.evidence_summary_list

    out["evidence"] = capo_assurance.types.evidence_summary_list.serialize_cbor(
        value["evidence"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListEvidenceOutput:
    out: ListEvidenceOutput = {}  # type: ignore[typeddict-item]
    if data.get("evidence") is not None:
        import capo_assurance.types.evidence_summary_list

        out["evidence"] = capo_assurance.types.evidence_summary_list.deserialize_cbor(
            data["evidence"]
        )
    else:
        out["evidence"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def redact_sensitive(value: ListEvidenceOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "evidence" in value:
        import capo_assurance.types.evidence_summary_list

        out["evidence"] = capo_assurance.types.evidence_summary_list.redact_sensitive(
            value["evidence"]
        )
    return out
