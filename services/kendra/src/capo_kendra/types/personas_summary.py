"""Generated from Smithy shape ``com.amazonaws.kendra#PersonasSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.entity_id
    import capo_kendra.types.persona
    import capo_kendra.types.timestamp


class PersonasSummary(TypedDict, closed=True):
    entity_id: NotRequired["capo_kendra.types.entity_id.EntityId"]
    """<p>The identifier of a user or group in your IAM Identity Center identity source. For example, a user ID could be an email.</p>"""
    persona: NotRequired["capo_kendra.types.persona.Persona"]
    """<p>The persona that defines the specific permissions of the user or group in your IAM Identity Center identity source. The available personas or access roles are <code>Owner</code> and <code>Viewer</code>. For more information on these personas, see <a href="https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html#access-search-experience">Providing access to your search page</a>.</p>"""
    created_at: NotRequired["capo_kendra.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the summary information was created.</p>"""
    updated_at: NotRequired["capo_kendra.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the summary information was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PersonasSummary:
    out: PersonasSummary = {}  # type: ignore[typeddict-item]
    if data.get("EntityId") is not None:
        out["entity_id"] = data["EntityId"]
    if data.get("Persona") is not None:
        import capo_kendra.types.persona

        out["persona"] = capo_kendra.types.persona._deserialize_aws_json_1_1(
            data["Persona"]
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
