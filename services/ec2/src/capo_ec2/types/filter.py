"""Generated from Smithy shape ``com.amazonaws.ec2#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.value_string_list


class Filter(TypedDict, closed=True):
    name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the filter. Filter names are case-sensitive.</p>"""
    values: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The filter values. Filter values are case-sensitive. If you specify multiple values for a filter, the values are joined with an <code>OR</code>, and the request returns all results that match any of the specified values.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: Filter, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "name" in value:
        pairs.append((f"{key_prefix}Name", str(value["name"])))
    if "values" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["values"], pairs, f"{key_prefix}Value"
        )
