"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#UpdateLookupRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.kms_key_arn
    import capo_cloudwatchomni.types.lookup_body
    import capo_cloudwatchomni.types.lookup_description
    import capo_cloudwatchomni.types.lookup_identifier
    import capo_cloudwatchomni.types.lookup_query_id


class UpdateLookupRequest(TypedDict, closed=True):
    identifier: "capo_cloudwatchomni.types.lookup_identifier.LookupIdentifier"
    """The id of the lookup table to update."""
    description: NotRequired[
        "capo_cloudwatchomni.types.lookup_description.LookupDescription"
    ]
    """The new description of the lookup table. Omit to leave the description unchanged, or supply an empty string to remove it, leaving the table with no description."""
    body: NotRequired["capo_cloudwatchomni.types.lookup_body.LookupBody"]
    """The replacement CSV content of the lookup table. Omit to leave the content unchanged. At most one of body and queryId may be specified."""
    query_id: NotRequired["capo_cloudwatchomni.types.lookup_query_id.LookupQueryId"]
    """The identifier of a query whose results become the lookup table's content."""
    kms_key_arn: NotRequired["capo_cloudwatchomni.types.kms_key_arn.KmsKeyArn"]
    """The ARN of a customer managed KMS key used to encrypt the lookup table's content."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateLookupRequest) -> dict:
    out: dict = {}
    out["identifier"] = value["identifier"]
    if "description" in value:
        out["description"] = value["description"]
    if "body" in value:
        out["body"] = value["body"]
    if "query_id" in value:
        out["queryId"] = value["query_id"]
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    return out


def deserialize_cbor(data: dict) -> UpdateLookupRequest:
    out: UpdateLookupRequest = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("body") is not None:
        out["body"] = data["body"]
    if data.get("queryId") is not None:
        out["query_id"] = data["queryId"]
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    return out


def redact_sensitive(value: UpdateLookupRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "body" in value:
        out["body"] = "*** Sensitive Data Redacted ***"
    return out
