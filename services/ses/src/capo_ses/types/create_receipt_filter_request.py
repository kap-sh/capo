"""Generated from Smithy shape ``com.amazonaws.ses#CreateReceiptFilterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.receipt_filter


class CreateReceiptFilterRequest(TypedDict, closed=True):
    filter: "capo_ses.types.receipt_filter.ReceiptFilter"
    """<p>A data structure that describes the IP address filter to create, which consists of a name, an IP address range, and whether to allow or block mail from it.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateReceiptFilterRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_ses.types.receipt_filter

    capo_ses.types.receipt_filter._serialize_query(
        value["filter"], pairs, f"{key_prefix}Filter"
    )
