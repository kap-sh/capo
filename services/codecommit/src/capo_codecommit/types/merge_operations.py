"""Generated from Smithy shape ``com.amazonaws.codecommit#MergeOperations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.change_type_enum


class MergeOperations(TypedDict, closed=True):
    source: NotRequired["capo_codecommit.types.change_type_enum.ChangeTypeEnum"]
    """<p>The operation (add, modify, or delete) on a file in the source of a merge or pull request.</p>"""
    destination: NotRequired["capo_codecommit.types.change_type_enum.ChangeTypeEnum"]
    """<p>The operation on a file in the destination of a merge or pull request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MergeOperations:
    out: MergeOperations = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        import capo_codecommit.types.change_type_enum

        out["source"] = (
            capo_codecommit.types.change_type_enum._deserialize_aws_json_1_1(
                data["source"]
            )
        )
    if data.get("destination") is not None:
        import capo_codecommit.types.change_type_enum

        out["destination"] = (
            capo_codecommit.types.change_type_enum._deserialize_aws_json_1_1(
                data["destination"]
            )
        )
    return out
