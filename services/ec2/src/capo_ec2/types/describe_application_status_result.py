"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeApplicationStatusResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.application_statuses_response_type
    import capo_ec2.types.string


class DescribeApplicationStatusResult(TypedDict, closed=True):
    application_statuses: NotRequired[
        "capo_ec2.types.application_statuses_response_type.ApplicationStatusesResponseType"
    ]
    """<p>The application statuses for the specified instances.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeApplicationStatusResult:
    out: DescribeApplicationStatusResult = {}  # type: ignore[typeddict-item]
    child_application_statuses = el.find("applicationStatusesResponseType")
    if child_application_statuses is not None:
        import capo_ec2.types.application_statuses_response_type

        out["application_statuses"] = (
            capo_ec2.types.application_statuses_response_type._deserialize_ec2_query(
                child_application_statuses
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
