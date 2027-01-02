"""Generated from Smithy shape ``com.amazonaws.ses#DeleteReceiptFilterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.receipt_filter_name


class DeleteReceiptFilterRequest(TypedDict, closed=True):
    filter_name: "capo_ses.types.receipt_filter_name.ReceiptFilterName"
    """<p>The name of the IP address filter to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteReceiptFilterRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}FilterName", str(value["filter_name"])))
