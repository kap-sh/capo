"""Generated from Smithy shape ``com.amazonaws.context#TaskStatistics``."""

from typing_extensions import NotRequired, TypedDict


class TaskStatistics(TypedDict, closed=True):
    number_of_documents_analyzed: NotRequired["int"]
    """<p>The number of input documents that the task has analyzed.</p>"""
    number_of_change_sets_created: NotRequired["int"]
    """<p>The number of change sets that the task has created.</p>"""
    number_of_change_sets_auto_approved: NotRequired["int"]
    """<p>The number of change sets that the agent context's curation policies published without review.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> TaskStatistics:
    out: TaskStatistics = {}  # type: ignore[typeddict-item]
    if data.get("numberOfDocumentsAnalyzed") is not None:
        out["number_of_documents_analyzed"] = data["numberOfDocumentsAnalyzed"]
    if data.get("numberOfChangeSetsCreated") is not None:
        out["number_of_change_sets_created"] = data["numberOfChangeSetsCreated"]
    if data.get("numberOfChangeSetsAutoApproved") is not None:
        out["number_of_change_sets_auto_approved"] = data[
            "numberOfChangeSetsAutoApproved"
        ]
    return out
