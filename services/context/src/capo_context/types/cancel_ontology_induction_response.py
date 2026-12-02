"""Generated from Smithy shape ``com.amazonaws.context#CancelOntologyInductionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_arn
    import capo_context.types.ontology_induction_identifier
    import capo_context.types.ontology_induction_status


class CancelOntologyInductionResponse(TypedDict, closed=True):
    id: "capo_context.types.ontology_induction_identifier.OntologyInductionIdentifier"
    """<p>The ID of the induction, assigned by AWS Context.</p>"""
    arn: "capo_context.types.ontology_induction_arn.OntologyInductionArn"
    """<p>The Amazon Resource Name (ARN) of the ontology induction.</p>"""
    status: "capo_context.types.ontology_induction_status.OntologyInductionStatus"
    """<p>The status of the induction after the cancel request. Always CANCELLED.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CancelOntologyInductionResponse) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    import capo_context.types.ontology_induction_status

    out["status"] = capo_context.types.ontology_induction_status.serialize_cbor(
        value["status"]
    )
    return out


def deserialize_cbor(data: dict) -> CancelOntologyInductionResponse:
    out: CancelOntologyInductionResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("status") is not None:
        import capo_context.types.ontology_induction_status

        out["status"] = capo_context.types.ontology_induction_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_context.types.ontology_induction_status.OntologyInductionStatus", ""
        )
    return out
