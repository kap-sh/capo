"""Generated from Smithy shape ``com.amazonaws.rdsdata#UpdateResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds_data.types.field_list


class UpdateResult(TypedDict, closed=True):
    generated_fields: NotRequired["capo_rds_data.types.field_list.FieldList"]
    """<p>Values for fields generated during the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateResult:
    out: UpdateResult = {}  # type: ignore[typeddict-item]
    if data.get("generatedFields") is not None:
        import capo_rds_data.types.field_list

        out["generated_fields"] = capo_rds_data.types.field_list._deserialize_json(
            data["generatedFields"]
        )
    return out
