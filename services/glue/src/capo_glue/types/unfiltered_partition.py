"""Generated from Smithy shape ``com.amazonaws.glue#UnfilteredPartition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.boolean
    import capo_glue.types.name_string_list
    import capo_glue.types.partition


class UnfilteredPartition(TypedDict, closed=True):
    partition: NotRequired["capo_glue.types.partition.Partition"]
    """<p>The partition object.</p>"""
    authorized_columns: NotRequired["capo_glue.types.name_string_list.NameStringList"]
    """<p>The list of columns the user has permissions to access.</p>"""
    is_registered_with_lake_formation: "capo_glue.types.boolean.Boolean"
    """<p>A Boolean value indicating that the partition location is registered with Lake Formation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UnfilteredPartition:
    out: UnfilteredPartition = {}  # type: ignore[typeddict-item]
    if data.get("Partition") is not None:
        import capo_glue.types.partition

        out["partition"] = capo_glue.types.partition._deserialize_aws_json_1_1(
            data["Partition"]
        )
    if data.get("AuthorizedColumns") is not None:
        import capo_glue.types.name_string_list

        out["authorized_columns"] = (
            capo_glue.types.name_string_list._deserialize_aws_json_1_1(
                data["AuthorizedColumns"]
            )
        )
    if data.get("IsRegisteredWithLakeFormation") is not None:
        out["is_registered_with_lake_formation"] = data["IsRegisteredWithLakeFormation"]
    else:
        out["is_registered_with_lake_formation"] = False
    return out
