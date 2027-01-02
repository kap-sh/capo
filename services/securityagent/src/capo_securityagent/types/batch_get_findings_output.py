"""Generated from Smithy shape ``com.amazonaws.securityagent#BatchGetFindingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.finding_id_list
    import capo_securityagent.types.finding_list


class BatchGetFindingsOutput(TypedDict, closed=True):
    findings: NotRequired["capo_securityagent.types.finding_list.FindingList"]
    """<p>The list of findings that were found.</p>"""
    not_found: NotRequired["capo_securityagent.types.finding_id_list.FindingIdList"]
    """<p>The list of finding identifiers that were not found.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetFindingsOutput:
    out: BatchGetFindingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("findings") is not None:
        import capo_securityagent.types.finding_list

        out["findings"] = capo_securityagent.types.finding_list._deserialize_json(
            data["findings"]
        )
    if data.get("notFound") is not None:
        import capo_securityagent.types.finding_id_list

        out["not_found"] = capo_securityagent.types.finding_id_list._deserialize_json(
            data["notFound"]
        )
    return out
