"""Generated from Smithy shape ``com.amazonaws.context#ImportOntologyTaskSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_reference_summary_list


class ImportOntologyTaskSummary(TypedDict, closed=True):
    ontologies: "capo_context.types.ontology_reference_summary_list.OntologyReferenceSummaryList"
    """<p>The ontologies that the task imports, in import order.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ImportOntologyTaskSummary) -> dict:
    out: dict = {}
    import capo_context.types.ontology_reference_summary_list

    out["ontologies"] = (
        capo_context.types.ontology_reference_summary_list.serialize_cbor(
            value["ontologies"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> ImportOntologyTaskSummary:
    out: ImportOntologyTaskSummary = {}  # type: ignore[typeddict-item]
    if data.get("ontologies") is not None:
        import capo_context.types.ontology_reference_summary_list

        out["ontologies"] = (
            capo_context.types.ontology_reference_summary_list.deserialize_cbor(
                data["ontologies"]
            )
        )
    else:
        out["ontologies"] = []
    return out
