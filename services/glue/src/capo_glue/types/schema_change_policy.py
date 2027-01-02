"""Generated from Smithy shape ``com.amazonaws.glue#SchemaChangePolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.delete_behavior
    import capo_glue.types.update_behavior


class SchemaChangePolicy(TypedDict, closed=True):
    update_behavior: NotRequired["capo_glue.types.update_behavior.UpdateBehavior"]
    """<p>The update behavior when the crawler finds a changed schema.</p>"""
    delete_behavior: NotRequired["capo_glue.types.delete_behavior.DeleteBehavior"]
    """<p>The deletion behavior when the crawler finds a deleted object.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SchemaChangePolicy) -> dict:
    out: dict = {}
    if "update_behavior" in value:
        import capo_glue.types.update_behavior

        out["UpdateBehavior"] = capo_glue.types.update_behavior._serialize_aws_json_1_1(
            value["update_behavior"]
        )
    if "delete_behavior" in value:
        import capo_glue.types.delete_behavior

        out["DeleteBehavior"] = capo_glue.types.delete_behavior._serialize_aws_json_1_1(
            value["delete_behavior"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> SchemaChangePolicy:
    out: SchemaChangePolicy = {}  # type: ignore[typeddict-item]
    if data.get("UpdateBehavior") is not None:
        import capo_glue.types.update_behavior

        out["update_behavior"] = (
            capo_glue.types.update_behavior._deserialize_aws_json_1_1(
                data["UpdateBehavior"]
            )
        )
    if data.get("DeleteBehavior") is not None:
        import capo_glue.types.delete_behavior

        out["delete_behavior"] = (
            capo_glue.types.delete_behavior._deserialize_aws_json_1_1(
                data["DeleteBehavior"]
            )
        )
    return out
