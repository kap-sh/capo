"""Generated from Smithy shape ``com.amazonaws.sns#GetSMSAttributesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sns.types.list_string


class GetSMSAttributesInput(TypedDict, closed=True):
    attributes: NotRequired["capo_sns.types.list_string.ListString"]
    """<p>A list of the individual attribute names, such as <code>MonthlySpendLimit</code>, for which you want values.</p> <p>For all attribute names, see <a href="https://docs.aws.amazon.com/sns/latest/api/API_SetSMSAttributes.html">SetSMSAttributes</a>.</p> <p>If you don't use this parameter, Amazon SNS returns all SMS attributes.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetSMSAttributesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "attributes" in value:
        import capo_sns.types.list_string

        capo_sns.types.list_string._serialize_query(
            value["attributes"], pairs, f"{key_prefix}attributes"
        )
