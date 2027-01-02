"""Generated from Smithy shape ``com.amazonaws.kendra#ThesaurusSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.thesaurus_id
    import capo_kendra.types.thesaurus_name
    import capo_kendra.types.thesaurus_status
    import capo_kendra.types.timestamp


class ThesaurusSummary(TypedDict, closed=True):
    id: NotRequired["capo_kendra.types.thesaurus_id.ThesaurusId"]
    """<p>The identifier of the thesaurus.</p>"""
    name: NotRequired["capo_kendra.types.thesaurus_name.ThesaurusName"]
    """<p>The name of the thesaurus.</p>"""
    status: NotRequired["capo_kendra.types.thesaurus_status.ThesaurusStatus"]
    """<p>The status of the thesaurus.</p>"""
    created_at: NotRequired["capo_kendra.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the thesaurus was created.</p>"""
    updated_at: NotRequired["capo_kendra.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the thesaurus was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ThesaurusSummary:
    out: ThesaurusSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_kendra.types.thesaurus_status

        out["status"] = capo_kendra.types.thesaurus_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("CreatedAt") is not None:
        import capo_kendra.types.timestamp

        out["created_at"] = capo_kendra.types.timestamp._deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_kendra.types.timestamp

        out["updated_at"] = capo_kendra.types.timestamp._deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    return out
