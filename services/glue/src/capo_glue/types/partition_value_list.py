"""Generated from Smithy shape ``com.amazonaws.glue#PartitionValueList``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.value_string_list


class PartitionValueList(TypedDict, closed=True):
    values: "capo_glue.types.value_string_list.ValueStringList"
    """<p>The list of values.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PartitionValueList) -> dict:
    out: dict = {}
    import capo_glue.types.value_string_list

    out["Values"] = capo_glue.types.value_string_list._serialize_aws_json_1_1(
        value["values"]
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> PartitionValueList:
    out: PartitionValueList = {}  # type: ignore[typeddict-item]
    if data.get("Values") is not None:
        import capo_glue.types.value_string_list

        out["values"] = capo_glue.types.value_string_list._deserialize_aws_json_1_1(
            data["Values"]
        )
    else:
        out["values"] = []
    return out
