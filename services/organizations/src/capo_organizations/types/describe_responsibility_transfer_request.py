"""Generated from Smithy shape ``com.amazonaws.organizations#DescribeResponsibilityTransferRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.responsibility_transfer_id


class DescribeResponsibilityTransferRequest(TypedDict, closed=True):
    id: "capo_organizations.types.responsibility_transfer_id.ResponsibilityTransferId"
    """<p>ID for the transfer.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeResponsibilityTransferRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    return out
