"""Generated from Smithy shape ``com.amazonaws.context#StartOntologyInductionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_arn
    import capo_context.types.ontology_induction_identifier
    import capo_context.types.ontology_induction_status


class StartOntologyInductionResponse(TypedDict, closed=True):
    id: "capo_context.types.ontology_induction_identifier.OntologyInductionIdentifier"
    """<p>The ID of the induction, assigned by AWS Context.</p>"""
    arn: "capo_context.types.ontology_induction_arn.OntologyInductionArn"
    """<p>The Amazon Resource Name (ARN) of the ontology induction.</p>"""
    status: "capo_context.types.ontology_induction_status.OntologyInductionStatus"
    """<p>Always INDUCING on a fresh start. The stored status on an idempotent replay. The ontology is created at DRAFT: GetOntologyInduction returns its ID from then on. It stays a draft until you publish it in the AWS Context console.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StartOntologyInductionResponse) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    import capo_context.types.ontology_induction_status

    out["status"] = capo_context.types.ontology_induction_status.serialize_cbor(
        value["status"]
    )
    return out


def deserialize_cbor(data: dict) -> StartOntologyInductionResponse:
    out: StartOntologyInductionResponse = {}  # type: ignore[typeddict-item]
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
