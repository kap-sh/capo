"""Generated from Smithy shape ``com.amazonaws.lakeformation#ColumnWildcard``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.column_names


class ColumnWildcard(TypedDict, closed=True):
    excluded_column_names: NotRequired[
        "capo_lakeformation.types.column_names.ColumnNames"
    ]
    """<p>Excludes column names. Any column with this name will be excluded.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnWildcard) -> dict:
    out: dict = {}
    if "excluded_column_names" in value:
        import capo_lakeformation.types.column_names

        out["ExcludedColumnNames"] = (
            capo_lakeformation.types.column_names._serialize_json(
                value["excluded_column_names"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ColumnWildcard:
    out: ColumnWildcard = {}  # type: ignore[typeddict-item]
    if data.get("ExcludedColumnNames") is not None:
        import capo_lakeformation.types.column_names

        out["excluded_column_names"] = (
            capo_lakeformation.types.column_names._deserialize_json(
                data["ExcludedColumnNames"]
            )
        )
    return out
