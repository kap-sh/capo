"""Generated from Smithy shape ``com.amazonaws.connectcases#RelatedItemTypeFilter``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_connectcases.errors import SerializationError
from capo_connectcases.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcases.types.comment_filter
    import capo_connectcases.types.connect_case_filter
    import capo_connectcases.types.contact_filter
    import capo_connectcases.types.custom_filter
    import capo_connectcases.types.file_filter
    import capo_connectcases.types.sla_filter


class RelatedItemTypeFilterContactMember(TypedDict, closed=True):
    contact: "capo_connectcases.types.contact_filter.ContactFilter"


class RelatedItemTypeFilterCommentMember(TypedDict, closed=True):
    comment: "capo_connectcases.types.comment_filter.CommentFilter"


class RelatedItemTypeFilterFileMember(TypedDict, closed=True):
    file: "capo_connectcases.types.file_filter.FileFilter"


class RelatedItemTypeFilterSlaMember(TypedDict, closed=True):
    sla: "capo_connectcases.types.sla_filter.SlaFilter"


class RelatedItemTypeFilterConnectCaseMember(TypedDict, closed=True):
    connectCase: "capo_connectcases.types.connect_case_filter.ConnectCaseFilter"


class RelatedItemTypeFilterCustomMember(TypedDict, closed=True):
    custom: "capo_connectcases.types.custom_filter.CustomFilter"


RelatedItemTypeFilter: TypeAlias = (
    RelatedItemTypeFilterContactMember
    | RelatedItemTypeFilterCommentMember
    | RelatedItemTypeFilterFileMember
    | RelatedItemTypeFilterSlaMember
    | RelatedItemTypeFilterConnectCaseMember
    | RelatedItemTypeFilterCustomMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RelatedItemTypeFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RelatedItemTypeFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "contact" in value:
        import capo_connectcases.types.contact_filter

        return {
            "contact": capo_connectcases.types.contact_filter._serialize_json(
                value["contact"]
            )
        }
    elif "comment" in value:
        import capo_connectcases.types.comment_filter

        return {
            "comment": capo_connectcases.types.comment_filter._serialize_json(
                value["comment"]
            )
        }
    elif "file" in value:
        import capo_connectcases.types.file_filter

        return {
            "file": capo_connectcases.types.file_filter._serialize_json(value["file"])
        }
    elif "sla" in value:
        import capo_connectcases.types.sla_filter

        return {"sla": capo_connectcases.types.sla_filter._serialize_json(value["sla"])}
    elif "connectCase" in value:
        import capo_connectcases.types.connect_case_filter

        return {
            "connectCase": capo_connectcases.types.connect_case_filter._serialize_json(
                value["connectCase"]
            )
        }
    elif "custom" in value:
        import capo_connectcases.types.custom_filter

        return {
            "custom": capo_connectcases.types.custom_filter._serialize_json(
                value["custom"]
            )
        }
    else:
        raise SerializationError("RelatedItemTypeFilter: no variant present")


def _redact_sensitive(value: RelatedItemTypeFilter) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sla" in value:
        import capo_connectcases.types.sla_filter

        out["sla"] = capo_connectcases.types.sla_filter._redact_sensitive(value["sla"])
    return out
