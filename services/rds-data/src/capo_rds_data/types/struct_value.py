"""Generated from Smithy shape ``com.amazonaws.rdsdata#StructValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds_data.types.array_value_list


class StructValue(TypedDict, closed=True):
    attributes: NotRequired["capo_rds_data.types.array_value_list.ArrayValueList"]
    """<p>The attributes returned in the record.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StructValue:
    out: StructValue = {}  # type: ignore[typeddict-item]
    if data.get("attributes") is not None:
        import capo_rds_data.types.array_value_list

        out["attributes"] = capo_rds_data.types.array_value_list._deserialize_json(
            data["attributes"]
        )
    return out
