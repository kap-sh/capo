"""Generated from Smithy shape ``com.amazonaws.context#GetOntologyInductionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_context.types.ontology_arn
    import capo_context.types.ontology_identifier
    import capo_context.types.ontology_induction_arn
    import capo_context.types.ontology_induction_failure
    import capo_context.types.ontology_induction_identifier
    import capo_context.types.ontology_induction_input_config_summary
    import capo_context.types.ontology_induction_prompt
    import capo_context.types.ontology_induction_status
    import capo_context.types.ontology_name
    import capo_context.types.user_defined_string


class GetOntologyInductionResponse(TypedDict, closed=True):
    id: "capo_context.types.ontology_induction_identifier.OntologyInductionIdentifier"
    """<p>The ID of the induction, assigned by AWS Context.</p>"""
    arn: "capo_context.types.ontology_induction_arn.OntologyInductionArn"
    """<p>The Amazon Resource Name (ARN) of the ontology induction.</p>"""
    status: "capo_context.types.ontology_induction_status.OntologyInductionStatus"
    """<p>The status of the ontology induction: <code>INDUCING</code> while it runs, then <code>DRAFT</code> once it has created a draft ontology, or <code>FAILED</code>. An induction that CancelOntologyInduction stops is <code>CANCELLED</code>. <code>DRAFT</code>, <code>FAILED</code>, and <code>CANCELLED</code> are final.</p>"""
    failure: NotRequired[
        "capo_context.types.ontology_induction_failure.OntologyInductionFailure"
    ]
    """<p>Why the induction is FAILED. Absent in every other status.</p>"""
    ontology_name: NotRequired["capo_context.types.ontology_name.OntologyName"]
    """<p>The name the induction's ontology gets, as StartOntologyInduction took it (<code>ontologyName</code>). Once the ontology exists, its current name is GetOntology's.</p>"""
    ontology_description: NotRequired[
        "capo_context.types.user_defined_string.UserDefinedString"
    ]
    """<p>The description the induction's ontology gets (<code>ontologyDescription</code>). Absent when there is none.</p>"""
    ontology_id: NotRequired[
        "capo_context.types.ontology_identifier.OntologyIdentifier"
    ]
    """<p>The ontology the induction created. Present exactly when the status is DRAFT: the ontology is created as DRAFT, in the same step that makes the induction DRAFT. Absent while INDUCING, and on a FAILED or CANCELLED induction, which never has an ontology. Returned even after the ontology is deleted.</p>"""
    ontology_arn: NotRequired["capo_context.types.ontology_arn.OntologyArn"]
    """<p>The ARN of <code>ontologyId</code>. Present when it is.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time when the ontology induction was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The date and time when the ontology induction was last updated. Set when the induction is created, and updated on every change, such as a change of status.</p>"""
    seed_ontology_id: NotRequired[
        "capo_context.types.ontology_identifier.OntologyIdentifier"
    ]
    """<p>The seed ontology the induction started from. Absent when started without a seed. Returned in every status.</p>"""
    prompt: NotRequired[
        "capo_context.types.ontology_induction_prompt.OntologyInductionPrompt"
    ]
    """<p>The prompt that the induction was started with. Absent if the induction was started without a prompt.</p>"""
    input_config: NotRequired[
        "capo_context.types.ontology_induction_input_config_summary.OntologyInductionInputConfigSummary"
    ]
    """<p>What the induction was started from, without the document content.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetOntologyInductionResponse) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    import capo_context.types.ontology_induction_status

    out["status"] = capo_context.types.ontology_induction_status.serialize_cbor(
        value["status"]
    )
    if "failure" in value:
        import capo_context.types.ontology_induction_failure

        out["failure"] = capo_context.types.ontology_induction_failure.serialize_cbor(
            value["failure"]
        )
    if "ontology_name" in value:
        out["ontologyName"] = value["ontology_name"]
    if "ontology_description" in value:
        out["ontologyDescription"] = value["ontology_description"]
    if "ontology_id" in value:
        out["ontologyId"] = value["ontology_id"]
    if "ontology_arn" in value:
        out["ontologyArn"] = value["ontology_arn"]
    import capo_context.types._prelude.timestamp

    out["createdAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_context.types._prelude.timestamp

    out["updatedAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    if "seed_ontology_id" in value:
        out["seedOntologyId"] = value["seed_ontology_id"]
    if "prompt" in value:
        out["prompt"] = value["prompt"]
    if "input_config" in value:
        import capo_context.types.ontology_induction_input_config_summary

        out["inputConfig"] = (
            capo_context.types.ontology_induction_input_config_summary.serialize_cbor(
                value["input_config"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> GetOntologyInductionResponse:
    out: GetOntologyInductionResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("failure") is not None:
        import capo_context.types.ontology_induction_failure

        out["failure"] = capo_context.types.ontology_induction_failure.deserialize_cbor(
            data["failure"]
        )
    if data.get("ontologyName") is not None:
        out["ontology_name"] = data["ontologyName"]
    if data.get("ontologyDescription") is not None:
        out["ontology_description"] = data["ontologyDescription"]
    if data.get("ontologyId") is not None:
        out["ontology_id"] = data["ontologyId"]
    if data.get("ontologyArn") is not None:
        out["ontology_arn"] = data["ontologyArn"]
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
    if data.get("seedOntologyId") is not None:
        out["seed_ontology_id"] = data["seedOntologyId"]
    if data.get("prompt") is not None:
        out["prompt"] = data["prompt"]
    if data.get("inputConfig") is not None:
        import capo_context.types.ontology_induction_input_config_summary

        out["input_config"] = (
            capo_context.types.ontology_induction_input_config_summary.deserialize_cbor(
                data["inputConfig"]
            )
        )
    return out


def redact_sensitive(value: GetOntologyInductionResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "failure" in value:
        import capo_context.types.ontology_induction_failure

        out["failure"] = capo_context.types.ontology_induction_failure.redact_sensitive(
            value["failure"]
        )
    if "prompt" in value:
        out["prompt"] = "*** Sensitive Data Redacted ***"
    if "input_config" in value:
        import capo_context.types.ontology_induction_input_config_summary

        out["input_config"] = (
            capo_context.types.ontology_induction_input_config_summary.redact_sensitive(
                value["input_config"]
            )
        )
    return out
