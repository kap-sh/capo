"""Generated from Smithy shape ``com.amazonaws.connectcases#RelatedItemContent``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_connectcases.errors import DeserializationError
from capo_connectcases.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcases.types.comment_content
    import capo_connectcases.types.connect_case_content
    import capo_connectcases.types.contact_content
    import capo_connectcases.types.custom_content
    import capo_connectcases.types.file_content
    import capo_connectcases.types.sla_content


class RelatedItemContentContactMember(TypedDict, closed=True):
    contact: "capo_connectcases.types.contact_content.ContactContent"


class RelatedItemContentCommentMember(TypedDict, closed=True):
    comment: "capo_connectcases.types.comment_content.CommentContent"


class RelatedItemContentFileMember(TypedDict, closed=True):
    file: "capo_connectcases.types.file_content.FileContent"


class RelatedItemContentSlaMember(TypedDict, closed=True):
    sla: "capo_connectcases.types.sla_content.SlaContent"


class RelatedItemContentConnectCaseMember(TypedDict, closed=True):
    connectCase: "capo_connectcases.types.connect_case_content.ConnectCaseContent"


class RelatedItemContentCustomMember(TypedDict, closed=True):
    custom: "capo_connectcases.types.custom_content.CustomContent"


RelatedItemContent: TypeAlias = (
    RelatedItemContentContactMember
    | RelatedItemContentCommentMember
    | RelatedItemContentFileMember
    | RelatedItemContentSlaMember
    | RelatedItemContentConnectCaseMember
    | RelatedItemContentCustomMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RelatedItemContent:
    if data.get("contact") is not None:
        import capo_connectcases.types.contact_content

        return {
            "contact": capo_connectcases.types.contact_content._deserialize_json(
                data["contact"]
            )
        }
    elif data.get("comment") is not None:
        import capo_connectcases.types.comment_content

        return {
            "comment": capo_connectcases.types.comment_content._deserialize_json(
                data["comment"]
            )
        }
    elif data.get("file") is not None:
        import capo_connectcases.types.file_content

        return {
            "file": capo_connectcases.types.file_content._deserialize_json(data["file"])
        }
    elif data.get("sla") is not None:
        import capo_connectcases.types.sla_content

        return {
            "sla": capo_connectcases.types.sla_content._deserialize_json(data["sla"])
        }
    elif data.get("connectCase") is not None:
        import capo_connectcases.types.connect_case_content

        return {
            "connectCase": capo_connectcases.types.connect_case_content._deserialize_json(
                data["connectCase"]
            )
        }
    elif data.get("custom") is not None:
        import capo_connectcases.types.custom_content

        return {
            "custom": capo_connectcases.types.custom_content._deserialize_json(
                data["custom"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RelatedItemContent: no recognized variant key")


def _redact_sensitive(value: RelatedItemContent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sla" in value:
        import capo_connectcases.types.sla_content

        out["sla"] = capo_connectcases.types.sla_content._redact_sensitive(value["sla"])
    return out
