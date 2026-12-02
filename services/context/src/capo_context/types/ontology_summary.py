"""Generated from Smithy shape ``com.amazonaws.context#OntologySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_context.types.ontology_arn
    import capo_context.types.ontology_identifier
    import capo_context.types.ontology_induction_identifier
    import capo_context.types.ontology_name
    import capo_context.types.ontology_status
    import capo_context.types.ontology_version_string
    import capo_context.types.user_defined_string


class OntologySummary(TypedDict, closed=True):
    id: "capo_context.types.ontology_identifier.OntologyIdentifier"
    """<p>The ID of the ontology, assigned by AWS Context.</p>"""
    arn: "capo_context.types.ontology_arn.OntologyArn"
    """<p>The ARN of the ontology. Always present: every listed ontology is customer-owned, so its ARN includes the account.</p>"""
    name: NotRequired["capo_context.types.ontology_name.OntologyName"]
    """<p>The ontology's current display name. Present on every summary: only customer-owned ontologies are listed, and each has a name.</p>"""
    description: NotRequired["capo_context.types.user_defined_string.UserDefinedString"]
    """<p>The description. Absent when the ontology has none.</p>"""
    status: "capo_context.types.ontology_status.OntologyStatus"
    """<p>The ontology's status. PUBLISHED for every ontology CreateOntology made.</p>"""
    updated_at: "datetime.datetime"
    """<p>When the ontology last changed. Equal to its creation time until the first update.</p>"""
    ontology_induction_id: NotRequired[
        "capo_context.types.ontology_induction_identifier.OntologyInductionIdentifier"
    ]
    """<p>The induction that made the ontology. Absent for an ontology CreateOntology made.</p>"""
    default_version: NotRequired[
        "capo_context.types.ontology_version_string.OntologyVersionString"
    ]
    """<p>The current DEFAULT version. While an induced ontology is DRAFT, its version 1.0.0, which has an empty template and no source until you publish the ontology in the AWS Context console.</p>"""
    published_at: NotRequired["datetime.datetime"]
    """<p>When that version was published as the DEFAULT. Absent while the ontology is DRAFT: a DRAFT ontology stays a draft until you publish it in the AWS Context console.</p>"""
    node_type_count: NotRequired["int"]
    """<p>Number of node types in the DEFAULT version's template. Absent for an ontology created before counts were stored.</p>"""
    edge_type_count: NotRequired["int"]
    """<p>Number of edge types in the DEFAULT version's template. Absent for an ontology created before counts were stored.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OntologySummary) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_context.types.ontology_status

    out["status"] = capo_context.types.ontology_status.serialize_cbor(value["status"])
    import capo_context.types._prelude.timestamp

    out["updatedAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    if "ontology_induction_id" in value:
        out["ontologyInductionId"] = value["ontology_induction_id"]
    if "default_version" in value:
        out["defaultVersion"] = value["default_version"]
    if "published_at" in value:
        import capo_context.types._prelude.timestamp

        out["publishedAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
            value["published_at"]
        )
    if "node_type_count" in value:
        out["nodeTypeCount"] = value["node_type_count"]
    if "edge_type_count" in value:
        out["edgeTypeCount"] = value["edge_type_count"]
    return out


def deserialize_cbor(data: dict) -> OntologySummary:
    out: OntologySummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_context.types.ontology_status

        out["status"] = capo_context.types.ontology_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_context.types.ontology_status.OntologyStatus", ""
        )
    if data.get("updatedAt") is not None:
        import capo_context.types._prelude.timestamp

        out["updated_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("ontologyInductionId") is not None:
        out["ontology_induction_id"] = data["ontologyInductionId"]
    if data.get("defaultVersion") is not None:
        out["default_version"] = data["defaultVersion"]
    if data.get("publishedAt") is not None:
        import capo_context.types._prelude.timestamp

        out["published_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["publishedAt"]
        )
    if data.get("nodeTypeCount") is not None:
        out["node_type_count"] = data["nodeTypeCount"]
    if data.get("edgeTypeCount") is not None:
        out["edge_type_count"] = data["edgeTypeCount"]
    return out
