"""Generated from Smithy shape ``com.amazonaws.iam#ReplacementValueEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.replacement_value_list_type


class ReplacementValueEntry(TypedDict, closed=True):
    values: "capo_iam.types.replacement_value_list_type.replacementValueListType"
    """<p>The list of replacement values for the template parameter.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ReplacementValueEntry, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_iam.types.replacement_value_list_type

    capo_iam.types.replacement_value_list_type._serialize_query(
        value["values"], pairs, f"{key_prefix}Values"
    )
