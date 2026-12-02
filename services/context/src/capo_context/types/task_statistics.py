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
def serialize_cbor(value: TaskStatistics) -> dict:
    out: dict = {}
    if "number_of_documents_analyzed" in value:
        out["numberOfDocumentsAnalyzed"] = value["number_of_documents_analyzed"]
    if "number_of_change_sets_created" in value:
        out["numberOfChangeSetsCreated"] = value["number_of_change_sets_created"]
    if "number_of_change_sets_auto_approved" in value:
        out["numberOfChangeSetsAutoApproved"] = value[
            "number_of_change_sets_auto_approved"
        ]
    return out


def deserialize_cbor(data: dict) -> TaskStatistics:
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
