"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CreateLookupRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.client_token
    import capo_cloudwatchomni.types.kms_key_arn
    import capo_cloudwatchomni.types.lookup_body
    import capo_cloudwatchomni.types.lookup_description
    import capo_cloudwatchomni.types.lookup_name
    import capo_cloudwatchomni.types.lookup_query_id
    import capo_cloudwatchomni.types.tag_map


class CreateLookupRequest(TypedDict, closed=True):
    name: "capo_cloudwatchomni.types.lookup_name.LookupName"
    """The name of the lookup table. Lookup table names must be unique within the account and Region."""
    description: NotRequired[
        "capo_cloudwatchomni.types.lookup_description.LookupDescription"
    ]
    """A description of the lookup table. An empty string is equivalent to omitting this field: the table is created with no description."""
    body: NotRequired["capo_cloudwatchomni.types.lookup_body.LookupBody"]
    """The CSV content of the lookup table. Exactly one of body and queryId must be specified."""
    query_id: NotRequired["capo_cloudwatchomni.types.lookup_query_id.LookupQueryId"]
    """The identifier of a query whose results become the lookup table's content."""
    kms_key_arn: NotRequired["capo_cloudwatchomni.types.kms_key_arn.KmsKeyArn"]
    """The ARN of a customer managed KMS key used to encrypt the lookup table's content."""
    tags: NotRequired["capo_cloudwatchomni.types.tag_map.TagMap"]
    """Resource tags."""
    client_token: NotRequired["capo_cloudwatchomni.types.client_token.ClientToken"]
    """Idempotency token for safe retries. Retrying with the same token returns the original lookup table instead of creating a duplicate."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateLookupRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "body" in value:
        out["body"] = value["body"]
    if "query_id" in value:
        out["queryId"] = value["query_id"]
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    if "tags" in value:
        import capo_cloudwatchomni.types.tag_map

        out["tags"] = capo_cloudwatchomni.types.tag_map._serialize_cbor(value["tags"])
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def _redact_sensitive(value: CreateLookupRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "body" in value:
        out["body"] = "*** Sensitive Data Redacted ***"
    return out
