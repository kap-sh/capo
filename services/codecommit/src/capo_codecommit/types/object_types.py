"""Generated from Smithy shape ``com.amazonaws.codecommit#ObjectTypes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.object_type_enum


class ObjectTypes(TypedDict, closed=True):
    source: NotRequired["capo_codecommit.types.object_type_enum.ObjectTypeEnum"]
    """<p>The type of the object in the source branch.</p>"""
    destination: NotRequired["capo_codecommit.types.object_type_enum.ObjectTypeEnum"]
    """<p>The type of the object in the destination branch.</p>"""
    base: NotRequired["capo_codecommit.types.object_type_enum.ObjectTypeEnum"]
    """<p>The type of the object in the base commit of the merge.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ObjectTypes:
    out: ObjectTypes = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        import capo_codecommit.types.object_type_enum

        out["source"] = (
            capo_codecommit.types.object_type_enum._deserialize_aws_json_1_1(
                data["source"]
            )
        )
    if data.get("destination") is not None:
        import capo_codecommit.types.object_type_enum

        out["destination"] = (
            capo_codecommit.types.object_type_enum._deserialize_aws_json_1_1(
                data["destination"]
            )
        )
    if data.get("base") is not None:
        import capo_codecommit.types.object_type_enum

        out["base"] = capo_codecommit.types.object_type_enum._deserialize_aws_json_1_1(
            data["base"]
        )
    return out
