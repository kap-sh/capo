"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_context.types.ontology_arn
    import capo_context.types.ontology_identifier
    import capo_context.types.ontology_induction_arn
    import capo_context.types.ontology_induction_identifier
    import capo_context.types.ontology_induction_status
    import capo_context.types.ontology_name
    import capo_context.types.user_defined_string


class OntologyInductionSummary(TypedDict, closed=True):
    id: "capo_context.types.ontology_induction_identifier.OntologyInductionIdentifier"
    """<p>The ID of the induction, assigned by AWS Context.</p>"""
    arn: "capo_context.types.ontology_induction_arn.OntologyInductionArn"
    """<p>The Amazon Resource Name (ARN) of the ontology induction.</p>"""
    ontology_name: NotRequired["capo_context.types.ontology_name.OntologyName"]
    """<p>The name the induction's ontology gets, as StartOntologyInduction took it (<code>ontologyName</code>). Renaming the ontology in the AWS Context console does not change this value: GetOntology and ListOntologies return its current name.</p>"""
    ontology_description: NotRequired[
        "capo_context.types.user_defined_string.UserDefinedString"
    ]
    """<p>The description the induction's ontology gets (<code>ontologyDescription</code>). Absent when there is none.</p>"""
    ontology_id: NotRequired[
        "capo_context.types.ontology_identifier.OntologyIdentifier"
    ]
    """<p>The ontology the induction created. Present exactly when the status is DRAFT: the ontology is created as DRAFT, in the same step that makes the induction DRAFT. Absent while INDUCING, and on a FAILED or CANCELLED induction, which never has an ontology.</p>"""
    ontology_arn: NotRequired["capo_context.types.ontology_arn.OntologyArn"]
    """<p>The ARN of <code>ontologyId</code>. Present when it is.</p>"""
    status: "capo_context.types.ontology_induction_status.OntologyInductionStatus"
    """<p>The status of the ontology induction: <code>INDUCING</code> while it runs, then <code>DRAFT</code> once it has created a draft ontology, or <code>FAILED</code>. An induction that CancelOntologyInduction stops is <code>CANCELLED</code>. <code>DRAFT</code>, <code>FAILED</code>, and <code>CANCELLED</code> are final.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time when the ontology induction was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The date and time when the ontology induction was last updated. Set when the induction is created, and updated on every change, such as a change of status.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OntologyInductionSummary) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    if "ontology_name" in value:
        out["ontologyName"] = value["ontology_name"]
    if "ontology_description" in value:
        out["ontologyDescription"] = value["ontology_description"]
    if "ontology_id" in value:
        out["ontologyId"] = value["ontology_id"]
    if "ontology_arn" in value:
        out["ontologyArn"] = value["ontology_arn"]
    import capo_context.types.ontology_induction_status

    out["status"] = capo_context.types.ontology_induction_status.serialize_cbor(
        value["status"]
    )
    import capo_context.types._prelude.timestamp

    out["createdAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_context.types._prelude.timestamp

    out["updatedAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    return out


def deserialize_cbor(data: dict) -> OntologyInductionSummary:
    out: OntologyInductionSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("ontologyName") is not None:
        out["ontology_name"] = data["ontologyName"]
    if data.get("ontologyDescription") is not None:
        out["ontology_description"] = data["ontologyDescription"]
    if data.get("ontologyId") is not None:
        out["ontology_id"] = data["ontologyId"]
    if data.get("ontologyArn") is not None:
        out["ontology_arn"] = data["ontologyArn"]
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
    if data.get("createdAt") is not None:
        import capo_context.types._prelude.timestamp

        out["created_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_context.types._prelude.timestamp

        out["updated_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
