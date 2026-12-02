"""Generated from Smithy shape ``com.amazonaws.context#StartOntologyInductionRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.client_token
    import capo_context.types.ontology_identifier
    import capo_context.types.ontology_induction_input_config
    import capo_context.types.ontology_induction_prompt
    import capo_context.types.ontology_name
    import capo_context.types.tag_map
    import capo_context.types.user_defined_string


class StartOntologyInductionRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_context.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to make the request idempotent. A retry of the same request with the same token returns the induction that the first request created, and the same token used with a different request returns a <code>ValidationException</code>. If that induction, or the ontology it created, was deleted since, a retry with the token fails with <code>ConflictException</code>.</p>"""
    ontology_name: "capo_context.types.ontology_name.OntologyName"
    """<p>The new ontology's display name.</p>"""
    ontology_description: NotRequired[
        "capo_context.types.user_defined_string.UserDefinedString"
    ]
    """<p>Optional. The new ontology's description. An empty string is the same as none.</p>"""
    input_config: "capo_context.types.ontology_induction_input_config.OntologyInductionInputConfig"
    """<p>The input to induce the ontology from. Set exactly one member.</p>"""
    seed_ontology_id: NotRequired[
        "capo_context.types.ontology_identifier.OntologyIdentifier"
    ]
    """<p>Optional. An existing ontology to start from, by ID or ARN. If you omit it, AWS Context induces the ontology from the documents alone. The seed must be an ontology that you own, it must be <code>PUBLISHED</code>, and its current version must be derived from a Turtle source document. You also need <code>context:GetOntology</code> permission on the seed. If the seed doesn't exist, the request fails with <code>ResourceNotFoundException</code>. If it can't be used, the request fails with <code>ValidationException</code>. If the seed's source document is deleted while the induction runs, is larger than 400,000 bytes, or doesn't parse, the induction fails with <code>SEED_INVALID</code>.</p>"""
    prompt: NotRequired[
        "capo_context.types.ontology_induction_prompt.OntologyInductionPrompt"
    ]
    """<p>Optional. Instructions for the induction.</p>"""
    tags: NotRequired["capo_context.types.tag_map.TagMap"]
    """<p>Tags to add to the induction when you create it: up to 200 in the request, of which at most 50 can be user tags. Keys can't start with <code>aws:</code>. To add tags, you also need <code>context:TagResource</code> permission on the new induction. If you specify more than 50 user tags, the request fails with <code>ServiceQuotaExceededException</code>, as on TagResource. If an AWS Organizations tag policy refuses a tag, the request fails with <code>ValidationException</code>. These tags go on the induction only. <code>ontologyTags</code> go on the ontology.</p>"""
    ontology_tags: NotRequired["capo_context.types.tag_map.TagMap"]
    """<p>Tags to add to the ontology the induction creates at DRAFT, with the same limits and rules as <code>tags</code>. They are checked here, and supplying them also requires <code>context:TagResource</code> on the new ontology. These tags go on the ontology only. <code>tags</code> go on the induction.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StartOntologyInductionRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["ontologyName"] = value["ontology_name"]
    if "ontology_description" in value:
        out["ontologyDescription"] = value["ontology_description"]
    import capo_context.types.ontology_induction_input_config

    out["inputConfig"] = (
        capo_context.types.ontology_induction_input_config.serialize_cbor(
            value["input_config"]
        )
    )
    if "seed_ontology_id" in value:
        out["seedOntologyId"] = value["seed_ontology_id"]
    if "prompt" in value:
        out["prompt"] = value["prompt"]
    if "tags" in value:
        import capo_context.types.tag_map

        out["tags"] = capo_context.types.tag_map.serialize_cbor(value["tags"])
    if "ontology_tags" in value:
        import capo_context.types.tag_map

        out["ontologyTags"] = capo_context.types.tag_map.serialize_cbor(
            value["ontology_tags"]
        )
    return out


def deserialize_cbor(data: dict) -> StartOntologyInductionRequest:
    out: StartOntologyInductionRequest = {}  # type: ignore[typeddict-item]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("ontologyName") is not None:
        out["ontology_name"] = data["ontologyName"]
    else:
        out["ontology_name"] = ""
    if data.get("ontologyDescription") is not None:
        out["ontology_description"] = data["ontologyDescription"]
    if data.get("inputConfig") is not None:
        import capo_context.types.ontology_induction_input_config

        out["input_config"] = (
            capo_context.types.ontology_induction_input_config.deserialize_cbor(
                data["inputConfig"]
            )
        )
    else:
        out["input_config"] = {"$unknown": {"name": ""}}
    if data.get("seedOntologyId") is not None:
        out["seed_ontology_id"] = data["seedOntologyId"]
    if data.get("prompt") is not None:
        out["prompt"] = data["prompt"]
    if data.get("tags") is not None:
        import capo_context.types.tag_map

        out["tags"] = capo_context.types.tag_map.deserialize_cbor(data["tags"])
    if data.get("ontologyTags") is not None:
        import capo_context.types.tag_map

        out["ontology_tags"] = capo_context.types.tag_map.deserialize_cbor(
            data["ontologyTags"]
        )
    return out


def redact_sensitive(value: StartOntologyInductionRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "input_config" in value:
        import capo_context.types.ontology_induction_input_config

        out["input_config"] = (
            capo_context.types.ontology_induction_input_config.redact_sensitive(
                value["input_config"]
            )
        )
    if "prompt" in value:
        out["prompt"] = "*** Sensitive Data Redacted ***"
    return out
