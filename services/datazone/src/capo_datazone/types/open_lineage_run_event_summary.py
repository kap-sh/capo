"""Generated from Smithy shape ``com.amazonaws.datazone#OpenLineageRunEventSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.name_identifier
    import capo_datazone.types.name_identifiers
    import capo_datazone.types.open_lineage_run_state


class OpenLineageRunEventSummary(TypedDict, closed=True):
    event_type: NotRequired[
        "capo_datazone.types.open_lineage_run_state.OpenLineageRunState"
    ]
    """<p>The event type of the open lineage run event summary.</p>"""
    run_id: NotRequired["str"]
    """<p>The runID of the open lineage run event summary.</p>"""
    job: NotRequired["capo_datazone.types.name_identifier.NameIdentifier"]
    """<p>The job of the open lineage run event summary.</p>"""
    inputs: NotRequired["capo_datazone.types.name_identifiers.NameIdentifiers"]
    """<p>The inputs of the open lineage run event summary.</p>"""
    outputs: NotRequired["capo_datazone.types.name_identifiers.NameIdentifiers"]
    """<p>The outputs of the open lineage run event summary.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OpenLineageRunEventSummary:
    out: OpenLineageRunEventSummary = {}  # type: ignore[typeddict-item]
    if data.get("eventType") is not None:
        import capo_datazone.types.open_lineage_run_state

        out["event_type"] = (
            capo_datazone.types.open_lineage_run_state._deserialize_json(
                data["eventType"]
            )
        )
    if data.get("runId") is not None:
        out["run_id"] = data["runId"]
    if data.get("job") is not None:
        import capo_datazone.types.name_identifier

        out["job"] = capo_datazone.types.name_identifier._deserialize_json(data["job"])
    if data.get("inputs") is not None:
        import capo_datazone.types.name_identifiers

        out["inputs"] = capo_datazone.types.name_identifiers._deserialize_json(
            data["inputs"]
        )
    if data.get("outputs") is not None:
        import capo_datazone.types.name_identifiers

        out["outputs"] = capo_datazone.types.name_identifiers._deserialize_json(
            data["outputs"]
        )
    return out
