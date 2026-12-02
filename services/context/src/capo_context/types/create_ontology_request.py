"""Generated from Smithy shape ``com.amazonaws.context#CreateOntologyRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.client_token
    import capo_context.types.ontology_name
    import capo_context.types.ontology_source
    import capo_context.types.ontology_source_format
    import capo_context.types.tag_map
    import capo_context.types.user_defined_string


class CreateOntologyRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_context.types.client_token.ClientToken"]
    """<p>Client idempotency token. A reused token with an identical request returns the existing ontology with no second write. A reused token with a different request (any member differs, for example <code>name</code>, <code>description</code>, <code>sourceFormat</code>, or <code>source</code>) is a ValidationException naming <code>clientToken</code>, never a ConflictException. The AWS SDKs generate the token automatically. A request that arrives without a token is a ValidationException.</p>"""
    name: "capo_context.types.ontology_name.OntologyName"
    """<p>Friendly display name for the ontology (for example, "Sales Org"). AWS Context assigns the ontology its opaque ID. This name is a non-unique label. You can rename the ontology in the AWS Context console.</p>"""
    description: NotRequired["capo_context.types.user_defined_string.UserDefinedString"]
    """<p>Optional description of the ontology. Part of the idempotency comparison on a replay.</p>"""
    source_format: "capo_context.types.ontology_source_format.OntologySourceFormat"
    """<p>The format of <code>source</code>. The only supported value is <code>TURTLE</code>.</p>"""
    source: "capo_context.types.ontology_source.OntologySource"
    """<p>An OWL ontology to derive the template from, in <code>sourceFormat</code>.</p>"""
    tags: NotRequired["capo_context.types.tag_map.TagMap"]
    """<p>Tags to add to the ontology when you create it: up to 200 in the request, of which at most 50 can be user tags. Keys can't start with <code>aws:</code>. To add tags, you also need <code>context:TagResource</code> permission on the new ontology. If you specify more than 50 user tags, the request fails with <code>ServiceQuotaExceededException</code>, as on TagResource. If an AWS Organizations tag policy refuses a tag, the request fails with <code>ValidationException</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateOntologyRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_context.types.ontology_source_format

    out["sourceFormat"] = capo_context.types.ontology_source_format.serialize_cbor(
        value["source_format"]
    )
    out["source"] = value["source"]
    if "tags" in value:
        import capo_context.types.tag_map

        out["tags"] = capo_context.types.tag_map.serialize_cbor(value["tags"])
    return out


def deserialize_cbor(data: dict) -> CreateOntologyRequest:
    out: CreateOntologyRequest = {}  # type: ignore[typeddict-item]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("sourceFormat") is not None:
        import capo_context.types.ontology_source_format

        out["source_format"] = (
            capo_context.types.ontology_source_format.deserialize_cbor(
                data["sourceFormat"]
            )
        )
    else:
        import typing

        out["source_format"] = typing.cast(
            "capo_context.types.ontology_source_format.OntologySourceFormat", ""
        )
    if data.get("source") is not None:
        out["source"] = data["source"]
    else:
        out["source"] = ""
    if data.get("tags") is not None:
        import capo_context.types.tag_map

        out["tags"] = capo_context.types.tag_map.deserialize_cbor(data["tags"])
    return out


def redact_sensitive(value: CreateOntologyRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "source" in value:
        out["source"] = "*** Sensitive Data Redacted ***"
    return out
