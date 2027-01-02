"""Generated from Smithy shape ``com.amazonaws.redshift#DescribeAccountAttributesMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.attribute_name_list


class DescribeAccountAttributesMessage(TypedDict, closed=True):
    attribute_names: NotRequired[
        "capo_redshift.types.attribute_name_list.AttributeNameList"
    ]
    """<p>A list of attribute names.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeAccountAttributesMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "attribute_names" in value:
        import capo_redshift.types.attribute_name_list

        capo_redshift.types.attribute_name_list._serialize_query(
            value["attribute_names"], pairs, f"{key_prefix}AttributeNames"
        )
