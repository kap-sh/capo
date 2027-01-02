"""Generated from Smithy shape ``com.amazonaws.cloudformation#RegisterPublisherOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.publisher_id


class RegisterPublisherOutput(TypedDict, closed=True):
    publisher_id: NotRequired["capo_cloudformation.types.publisher_id.PublisherId"]
    """<p>The ID assigned this account by CloudFormation for publishing extensions.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RegisterPublisherOutput:
    out: RegisterPublisherOutput = {}  # type: ignore[typeddict-item]
    child_publisher_id = el.find("PublisherId")
    if child_publisher_id is not None:
        out["publisher_id"] = str(child_publisher_id.text or "")
    return out
