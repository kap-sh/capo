"""Generated from Smithy shape ``com.amazonaws.comprehend#RelationshipsListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.relationship_type
    import capo_comprehend.types.string_list


class RelationshipsListItem(TypedDict, closed=True):
    ids: NotRequired["capo_comprehend.types.string_list.StringList"]
    """<p>Identifers of the child blocks.</p>"""
    type: NotRequired["capo_comprehend.types.relationship_type.RelationshipType"]
    """<p>Only supported relationship is a child relationship.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RelationshipsListItem:
    out: RelationshipsListItem = {}  # type: ignore[typeddict-item]
    if data.get("Ids") is not None:
        import capo_comprehend.types.string_list

        out["ids"] = capo_comprehend.types.string_list._deserialize_aws_json_1_1(
            data["Ids"]
        )
    if data.get("Type") is not None:
        import capo_comprehend.types.relationship_type

        out["type"] = capo_comprehend.types.relationship_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> RelationshipsListItem:
    out: RelationshipsListItem = {}  # type: ignore[typeddict-item]
    if data.get("Ids") is not None:
        import capo_comprehend.types.string_list

        out["ids"] = capo_comprehend.types.string_list._deserialize_cbor(data["Ids"])
    if data.get("Type") is not None:
        import capo_comprehend.types.relationship_type

        out["type"] = capo_comprehend.types.relationship_type._deserialize_cbor(
            data["Type"]
        )
    return out
