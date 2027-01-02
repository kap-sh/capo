"""Generated from Smithy shape ``com.amazonaws.connect#DescribeContactFlowResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_flow


class DescribeContactFlowResponse(TypedDict, closed=True):
    contact_flow: NotRequired["capo_connect.types.contact_flow.ContactFlow"]
    """<p>Information about the flow.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeContactFlowResponse:
    out: DescribeContactFlowResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactFlow") is not None:
        import capo_connect.types.contact_flow

        out["contact_flow"] = capo_connect.types.contact_flow._deserialize_json(
            data["ContactFlow"]
        )
    return out
