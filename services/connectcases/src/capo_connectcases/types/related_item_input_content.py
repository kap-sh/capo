"""Generated from Smithy shape ``com.amazonaws.connectcases#RelatedItemInputContent``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_connectcases.errors import SerializationError
from capo_connectcases.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcases.types.comment_content
    import capo_connectcases.types.connect_case_input_content
    import capo_connectcases.types.contact
    import capo_connectcases.types.custom_input_content
    import capo_connectcases.types.file_content
    import capo_connectcases.types.sla_input_content


class RelatedItemInputContentContactMember(TypedDict, closed=True):
    contact: "capo_connectcases.types.contact.Contact"


class RelatedItemInputContentCommentMember(TypedDict, closed=True):
    comment: "capo_connectcases.types.comment_content.CommentContent"


class RelatedItemInputContentFileMember(TypedDict, closed=True):
    file: "capo_connectcases.types.file_content.FileContent"


class RelatedItemInputContentSlaMember(TypedDict, closed=True):
    sla: "capo_connectcases.types.sla_input_content.SlaInputContent"


class RelatedItemInputContentConnectCaseMember(TypedDict, closed=True):
    connectCase: (
        "capo_connectcases.types.connect_case_input_content.ConnectCaseInputContent"
    )


class RelatedItemInputContentCustomMember(TypedDict, closed=True):
    custom: "capo_connectcases.types.custom_input_content.CustomInputContent"


RelatedItemInputContent: TypeAlias = (
    RelatedItemInputContentContactMember
    | RelatedItemInputContentCommentMember
    | RelatedItemInputContentFileMember
    | RelatedItemInputContentSlaMember
    | RelatedItemInputContentConnectCaseMember
    | RelatedItemInputContentCustomMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RelatedItemInputContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RelatedItemInputContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "contact" in value:
        import capo_connectcases.types.contact

        return {
            "contact": capo_connectcases.types.contact._serialize_json(value["contact"])
        }
    elif "comment" in value:
        import capo_connectcases.types.comment_content

        return {
            "comment": capo_connectcases.types.comment_content._serialize_json(
                value["comment"]
            )
        }
    elif "file" in value:
        import capo_connectcases.types.file_content

        return {
            "file": capo_connectcases.types.file_content._serialize_json(value["file"])
        }
    elif "sla" in value:
        import capo_connectcases.types.sla_input_content

        return {
            "sla": capo_connectcases.types.sla_input_content._serialize_json(
                value["sla"]
            )
        }
    elif "connectCase" in value:
        import capo_connectcases.types.connect_case_input_content

        return {
            "connectCase": capo_connectcases.types.connect_case_input_content._serialize_json(
                value["connectCase"]
            )
        }
    elif "custom" in value:
        import capo_connectcases.types.custom_input_content

        return {
            "custom": capo_connectcases.types.custom_input_content._serialize_json(
                value["custom"]
            )
        }
    else:
        raise SerializationError("RelatedItemInputContent: no variant present")


def _redact_sensitive(value: RelatedItemInputContent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sla" in value:
        import capo_connectcases.types.sla_input_content

        out["sla"] = capo_connectcases.types.sla_input_content._redact_sensitive(
            value["sla"]
        )
    return out
