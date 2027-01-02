"""Generated from Smithy shape ``com.amazonaws.connectcases#RelatedItemUpdateContent``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connectcases.errors import SerializationError
from capo_connectcases.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcases.types.comment_update_content
    import capo_connectcases.types.custom_update_content
    import capo_connectcases.types.sla_update_content


class RelatedItemUpdateContentCommentMember(TypedDict, closed=True):
    comment: "capo_connectcases.types.comment_update_content.CommentUpdateContent"


class RelatedItemUpdateContentCustomMember(TypedDict, closed=True):
    custom: "capo_connectcases.types.custom_update_content.CustomUpdateContent"


class RelatedItemUpdateContentSlaMember(TypedDict, closed=True):
    sla: "capo_connectcases.types.sla_update_content.SlaUpdateContent"


RelatedItemUpdateContent: TypeAlias = (
    RelatedItemUpdateContentCommentMember
    | RelatedItemUpdateContentCustomMember
    | RelatedItemUpdateContentSlaMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RelatedItemUpdateContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RelatedItemUpdateContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "comment" in value:
        import capo_connectcases.types.comment_update_content

        return {
            "comment": capo_connectcases.types.comment_update_content._serialize_json(
                value["comment"]
            )
        }
    elif "custom" in value:
        import capo_connectcases.types.custom_update_content

        return {
            "custom": capo_connectcases.types.custom_update_content._serialize_json(
                value["custom"]
            )
        }
    elif "sla" in value:
        import capo_connectcases.types.sla_update_content

        return {
            "sla": capo_connectcases.types.sla_update_content._serialize_json(
                value["sla"]
            )
        }
    else:
        raise SerializationError("RelatedItemUpdateContent: no variant present")
