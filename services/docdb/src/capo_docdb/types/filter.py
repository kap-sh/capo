"""Generated from Smithy shape ``com.amazonaws.docdb#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_docdb.types.filter_value_list
    import capo_docdb.types.string


class Filter(TypedDict, closed=True):
    name: NotRequired["capo_docdb.types.string.String"]
    """<p>The name of the filter. Filter names are case sensitive.</p>"""
    values: NotRequired["capo_docdb.types.filter_value_list.FilterValueList"]
    """<p>One or more filter values. Filter values are case sensitive.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(value: Filter, pairs: list[tuple[str, str]], prefix: str) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "name" in value:
        pairs.append((f"{key_prefix}Name", str(value["name"])))
    if "values" in value:
        import capo_docdb.types.filter_value_list

        capo_docdb.types.filter_value_list._serialize_query(
            value["values"], pairs, f"{key_prefix}Values"
        )
