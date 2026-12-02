"""Generated from Smithy shape ``com.amazonaws.context#GetOntologyResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_context.types.ontology_arn
    import capo_context.types.ontology_draft_revision
    import capo_context.types.ontology_identifier
    import capo_context.types.ontology_induction_identifier
    import capo_context.types.ontology_name
    import capo_context.types.ontology_source
    import capo_context.types.ontology_source_format
    import capo_context.types.ontology_status
    import capo_context.types.ontology_template
    import capo_context.types.ontology_validation_issues
    import capo_context.types.ontology_version_string
    import capo_context.types.user_defined_string


class GetOntologyResponse(TypedDict, closed=True):
    arn: "capo_context.types.ontology_arn.OntologyArn"
    """<p>The ARN of the ontology. It has no account for an AWS managed ontology, and includes the account for a customer-owned one. Use it to address the same ontology again.</p>"""
    version: "capo_context.types.ontology_version_string.OntologyVersionString"
    """<p>The version of the ontology, in MAJOR.MINOR.PATCH form, for example <code>1.0.0</code>.</p>"""
    template: NotRequired["capo_context.types.ontology_template.OntologyTemplate"]
    """<p>The serialized template JSON for this version (see OntologyTemplate).</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>When this version was created. Absent when the stored version carries no creation time.</p>"""
    published_at: NotRequired["datetime.datetime"]
    """<p>Publish time of the DEFAULT version. Absent for non-default versions, and while the ontology is DRAFT: a DRAFT ontology stays a draft until you publish it in the AWS Context console.</p>"""
    name: NotRequired["capo_context.types.ontology_name.OntologyName"]
    """<p>The ontology's current display name. The same for every version. Absent for an AWS managed ontology, which has no name, and for a customer-owned ontology that was created without a name and hasn't been named since.</p>"""
    description: NotRequired["capo_context.types.user_defined_string.UserDefinedString"]
    """<p>The ontology's description. The same for every version. Absent when the ontology has none.</p>"""
    derivation_version: NotRequired["str"]
    """<p>Identifies the derivation rules that produced this template. Node ID formulas don't change after a version is published.</p>"""
    id: "capo_context.types.ontology_identifier.OntologyIdentifier"
    """<p>The ID of the ontology, assigned by AWS Context.</p>"""
    status: "capo_context.types.ontology_status.OntologyStatus"
    """<p>The ontology's status. PUBLISHED for every ontology CreateOntology made. Check it before using the template: a DRAFT ontology stays a draft until you publish it in the AWS Context console, and until then its template is the empty template of version 1.0.0 and GetOntology returns the draft.</p>"""
    updated_at: "datetime.datetime"
    """<p>When the ontology itself last changed. Equal to the ontology's creation time until the first update. The top-level <code>createdAt</code> (from the version fields) is the returned version's creation time, not the ontology's.</p>"""
    ontology_induction_id: NotRequired[
        "capo_context.types.ontology_induction_identifier.OntologyInductionIdentifier"
    ]
    """<p>The induction that made the ontology. Absent for an ontology CreateOntology made.</p>"""
    source: NotRequired["capo_context.types.ontology_source.OntologySource"]
    """<p>The source document of the returned version, or the draft of a <code>DRAFT</code> ontology, with or without <code>version</code>. Set only when the request set <code>sourceFormat</code>. Absent otherwise.</p>"""
    source_format: NotRequired[
        "capo_context.types.ontology_source_format.OntologySourceFormat"
    ]
    """<p>The format of the version's source document. On a <code>DRAFT</code>, <code>TURTLE</code>, the format of the draft. Set whether or not the request asked for <code>source</code>, and a <code>source</code> in the response is in this format. On an AWS managed ontology, it names the format that its template was derived from, but its source is never returned (see <code>sourceFormat</code> on the request).</p>"""
    revision_id: NotRequired[
        "capo_context.types.ontology_draft_revision.OntologyDraftRevision"
    ]
    """<p>The revision of the draft. Set only for a DRAFT ontology.</p>"""
    validation_issues: NotRequired[
        "capo_context.types.ontology_validation_issues.OntologyValidationIssues"
    ]
    """<p>Non-fatal warnings raised while deriving the returned version. On a DRAFT, the warnings from deriving the draft.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetOntologyResponse) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    out["version"] = value["version"]
    if "template" in value:
        out["template"] = value["template"]
    if "created_at" in value:
        import capo_context.types._prelude.timestamp

        out["createdAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
            value["created_at"]
        )
    if "published_at" in value:
        import capo_context.types._prelude.timestamp

        out["publishedAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
            value["published_at"]
        )
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "derivation_version" in value:
        out["derivationVersion"] = value["derivation_version"]
    out["id"] = value["id"]
    import capo_context.types.ontology_status

    out["status"] = capo_context.types.ontology_status.serialize_cbor(value["status"])
    import capo_context.types._prelude.timestamp

    out["updatedAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    if "ontology_induction_id" in value:
        out["ontologyInductionId"] = value["ontology_induction_id"]
    if "source" in value:
        out["source"] = value["source"]
    if "source_format" in value:
        import capo_context.types.ontology_source_format

        out["sourceFormat"] = capo_context.types.ontology_source_format.serialize_cbor(
            value["source_format"]
        )
    if "revision_id" in value:
        out["revisionId"] = value["revision_id"]
    if "validation_issues" in value:
        import capo_context.types.ontology_validation_issues

        out["validationIssues"] = (
            capo_context.types.ontology_validation_issues.serialize_cbor(
                value["validation_issues"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> GetOntologyResponse:
    out: GetOntologyResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = ""
    if data.get("template") is not None:
        out["template"] = data["template"]
    if data.get("createdAt") is not None:
        import capo_context.types._prelude.timestamp

        out["created_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    if data.get("publishedAt") is not None:
        import capo_context.types._prelude.timestamp

        out["published_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["publishedAt"]
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("derivationVersion") is not None:
        out["derivation_version"] = data["derivationVersion"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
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
    if data.get("source") is not None:
        out["source"] = data["source"]
    if data.get("sourceFormat") is not None:
        import capo_context.types.ontology_source_format

        out["source_format"] = (
            capo_context.types.ontology_source_format.deserialize_cbor(
                data["sourceFormat"]
            )
        )
    if data.get("revisionId") is not None:
        out["revision_id"] = data["revisionId"]
    if data.get("validationIssues") is not None:
        import capo_context.types.ontology_validation_issues

        out["validation_issues"] = (
            capo_context.types.ontology_validation_issues.deserialize_cbor(
                data["validationIssues"]
            )
        )
    return out


def redact_sensitive(value: GetOntologyResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "template" in value:
        out["template"] = "*** Sensitive Data Redacted ***"
    if "source" in value:
        out["source"] = "*** Sensitive Data Redacted ***"
    if "validation_issues" in value:
        import capo_context.types.ontology_validation_issues

        out["validation_issues"] = (
            capo_context.types.ontology_validation_issues.redact_sensitive(
                value["validation_issues"]
            )
        )
    return out
