"""Generated from Smithy shape ``com.amazonaws.redshift#RecommendedAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.recommended_action_type
    import capo_redshift.types.string


class RecommendedAction(TypedDict, closed=True):
    text: NotRequired["capo_redshift.types.string.String"]
    """<p>The specific instruction about the command.</p>"""
    database: NotRequired["capo_redshift.types.string.String"]
    """<p>The database name to perform the action on. Only applicable if the type of command is SQL.</p>"""
    command: NotRequired["capo_redshift.types.string.String"]
    """<p>The command to run.</p>"""
    type: NotRequired[
        "capo_redshift.types.recommended_action_type.RecommendedActionType"
    ]
    """<p>The type of command.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RecommendedAction:
    out: RecommendedAction = {}  # type: ignore[typeddict-item]
    child_text = el.find("Text")
    if child_text is not None:
        out["text"] = str(child_text.text or "")
    child_database = el.find("Database")
    if child_database is not None:
        out["database"] = str(child_database.text or "")
    child_command = el.find("Command")
    if child_command is not None:
        out["command"] = str(child_command.text or "")
    child_type = el.find("Type")
    if child_type is not None:
        import capo_redshift.types.recommended_action_type

        out["type"] = capo_redshift.types.recommended_action_type._deserialize_query(
            child_type
        )
    return out
