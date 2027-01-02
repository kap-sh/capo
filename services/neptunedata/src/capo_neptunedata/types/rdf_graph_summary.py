"""Generated from Smithy shape ``com.amazonaws.neptunedata#RDFGraphSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.classes
    import capo_neptunedata.types.long_valued_map_list
    import capo_neptunedata.types.subject_structures


class RDFGraphSummary(TypedDict, closed=True):
    num_distinct_subjects: NotRequired["int"]
    """<p>The number of distinct subjects in the graph.</p>"""
    num_distinct_predicates: NotRequired["int"]
    """<p>The number of distinct predicates in the graph.</p>"""
    num_quads: NotRequired["int"]
    """<p>The number of quads in the graph.</p>"""
    num_classes: NotRequired["int"]
    """<p>The number of classes in the graph.</p>"""
    classes: NotRequired["capo_neptunedata.types.classes.Classes"]
    """<p>A list of the classes in the graph.</p>"""
    predicates: NotRequired[
        "capo_neptunedata.types.long_valued_map_list.LongValuedMapList"
    ]
    """<p>"A list of predicates in the graph, along with the predicate counts.</p>"""
    subject_structures: NotRequired[
        "capo_neptunedata.types.subject_structures.SubjectStructures"
    ]
    """<p>This field is only present when the request mode is <code>DETAILED</code>. It contains a list of subject structures.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RDFGraphSummary:
    out: RDFGraphSummary = {}  # type: ignore[typeddict-item]
    if data.get("numDistinctSubjects") is not None:
        out["num_distinct_subjects"] = data["numDistinctSubjects"]
    if data.get("numDistinctPredicates") is not None:
        out["num_distinct_predicates"] = data["numDistinctPredicates"]
    if data.get("numQuads") is not None:
        out["num_quads"] = data["numQuads"]
    if data.get("numClasses") is not None:
        out["num_classes"] = data["numClasses"]
    if data.get("classes") is not None:
        import capo_neptunedata.types.classes

        out["classes"] = capo_neptunedata.types.classes._deserialize_json(
            data["classes"]
        )
    if data.get("predicates") is not None:
        import capo_neptunedata.types.long_valued_map_list

        out["predicates"] = (
            capo_neptunedata.types.long_valued_map_list._deserialize_json(
                data["predicates"]
            )
        )
    if data.get("subjectStructures") is not None:
        import capo_neptunedata.types.subject_structures

        out["subject_structures"] = (
            capo_neptunedata.types.subject_structures._deserialize_json(
                data["subjectStructures"]
            )
        )
    return out
