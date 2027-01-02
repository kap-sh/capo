"""Generated from Smithy shape ``com.amazonaws.macie2#BatchGetCustomDataIdentifierSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__boolean
    import capo_macie2.types.__string
    import capo_macie2.types.__timestamp_iso8601


class BatchGetCustomDataIdentifierSummary(TypedDict, closed=True):
    arn: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the custom data identifier.</p>"""
    created_at: NotRequired["capo_macie2.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The date and time, in UTC and extended ISO 8601 format, when the custom data identifier was created.</p>"""
    deleted: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether the custom data identifier was deleted. If you delete a custom data identifier, Amazon Macie doesn't delete it permanently. Instead, it soft deletes the identifier.</p>"""
    description: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The custom description of the custom data identifier.</p>"""
    id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the custom data identifier.</p>"""
    name: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The custom name of the custom data identifier.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetCustomDataIdentifierSummary:
    out: BatchGetCustomDataIdentifierSummary = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("createdAt") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["created_at"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["createdAt"]
        )
    if data.get("deleted") is not None:
        out["deleted"] = data["deleted"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
