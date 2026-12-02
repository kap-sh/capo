"""Generated from Smithy shape ``com.amazonaws.context#CreateOntologyResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_context.types.ontology_arn
    import capo_context.types.ontology_identifier
    import capo_context.types.ontology_name
    import capo_context.types.ontology_validation_issues
    import capo_context.types.ontology_version_string
    import capo_context.types.user_defined_string


class CreateOntologyResponse(TypedDict, closed=True):
    id: "capo_context.types.ontology_identifier.OntologyIdentifier"
    """<p>The ID of the ontology, assigned by AWS Context.</p>"""
    arn: "capo_context.types.ontology_arn.OntologyArn"
    """<p>The ARN of the created ontology.</p>"""
    updated_at: "datetime.datetime"
    """<p>When the ontology last changed. On create, the creation time. On a replay, the current value.</p>"""
    name: NotRequired["capo_context.types.ontology_name.OntologyName"]
    """<p>The display name as stored. On a replay, the current one.</p>"""
    description: NotRequired["capo_context.types.user_defined_string.UserDefinedString"]
    """<p>The description as stored. Absent when there is none. On a replay, the current one.</p>"""
    version: NotRequired[
        "capo_context.types.ontology_version_string.OntologyVersionString"
    ]
    """<p>The initial version that CreateOntology created, in MAJOR.MINOR.PATCH form, for example <code>1.0.0</code>.</p>"""
    validation_issues: NotRequired[
        "capo_context.types.ontology_validation_issues.OntologyValidationIssues"
    ]
    """<p>Non-fatal warnings from the derivation, such as <code>SYNTHESIZED_NODE_ID</code> or a widened datatype. AWS Context also stores them on the version, and GetOntology returns them in <code>validationIssues</code>. Absent or empty if the derivation produced no warnings.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateOntologyResponse) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    import capo_context.types._prelude.timestamp

    out["updatedAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "version" in value:
        out["version"] = value["version"]
    if "validation_issues" in value:
        import capo_context.types.ontology_validation_issues

        out["validationIssues"] = (
            capo_context.types.ontology_validation_issues.serialize_cbor(
                value["validation_issues"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> CreateOntologyResponse:
    out: CreateOntologyResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("updatedAt") is not None:
        import capo_context.types._prelude.timestamp

        out["updated_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("validationIssues") is not None:
        import capo_context.types.ontology_validation_issues

        out["validation_issues"] = (
            capo_context.types.ontology_validation_issues.deserialize_cbor(
                data["validationIssues"]
            )
        )
    return out


def redact_sensitive(value: CreateOntologyResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "validation_issues" in value:
        import capo_context.types.ontology_validation_issues

        out["validation_issues"] = (
            capo_context.types.ontology_validation_issues.redact_sensitive(
                value["validation_issues"]
            )
        )
    return out
