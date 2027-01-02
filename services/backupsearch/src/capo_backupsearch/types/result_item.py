"""Generated from Smithy shape ``com.amazonaws.backupsearch#ResultItem``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_backupsearch.errors import DeserializationError
from capo_backupsearch.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_backupsearch.types.ebs_result_item
    import capo_backupsearch.types.s3_result_item


class ResultItemS3ResultItemMember(TypedDict, closed=True):
    S3ResultItem: "capo_backupsearch.types.s3_result_item.S3ResultItem"


class ResultItemEBSResultItemMember(TypedDict, closed=True):
    EBSResultItem: "capo_backupsearch.types.ebs_result_item.EBSResultItem"


ResultItem: TypeAlias = (
    ResultItemS3ResultItemMember | ResultItemEBSResultItemMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResultItem:
    if data.get("S3ResultItem") is not None:
        import capo_backupsearch.types.s3_result_item

        return {
            "S3ResultItem": capo_backupsearch.types.s3_result_item._deserialize_json(
                data["S3ResultItem"]
            )
        }
    elif data.get("EBSResultItem") is not None:
        import capo_backupsearch.types.ebs_result_item

        return {
            "EBSResultItem": capo_backupsearch.types.ebs_result_item._deserialize_json(
                data["EBSResultItem"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ResultItem: no recognized variant key")


def _redact_sensitive(value: ResultItem) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "S3ResultItem" in value:
        import capo_backupsearch.types.s3_result_item

        out["S3ResultItem"] = capo_backupsearch.types.s3_result_item._redact_sensitive(
            value["S3ResultItem"]
        )
    if "EBSResultItem" in value:
        import capo_backupsearch.types.ebs_result_item

        out["EBSResultItem"] = (
            capo_backupsearch.types.ebs_result_item._redact_sensitive(
                value["EBSResultItem"]
            )
        )
    return out
