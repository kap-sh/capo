"""Generated from Smithy shape ``com.amazonaws.quicksight#TablePinnedFieldOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.table_field_order_list


class TablePinnedFieldOptions(TypedDict, closed=True):
    pinned_left_fields: NotRequired[
        "capo_quicksight.types.table_field_order_list.TableFieldOrderList"
    ]
    """<p>A list of columns to be pinned to the left of a table visual.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TablePinnedFieldOptions) -> dict:
    out: dict = {}
    if "pinned_left_fields" in value:
        import capo_quicksight.types.table_field_order_list

        out["PinnedLeftFields"] = (
            capo_quicksight.types.table_field_order_list._serialize_json(
                value["pinned_left_fields"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TablePinnedFieldOptions:
    out: TablePinnedFieldOptions = {}  # type: ignore[typeddict-item]
    if data.get("PinnedLeftFields") is not None:
        import capo_quicksight.types.table_field_order_list

        out["pinned_left_fields"] = (
            capo_quicksight.types.table_field_order_list._deserialize_json(
                data["PinnedLeftFields"]
            )
        )
    return out
