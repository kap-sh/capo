"""Generated from Smithy shape ``com.amazonaws.polly#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_polly.types.amazon_resource_name


class ListTagsForResourceInput(TypedDict, closed=True):
    resource_arn: "capo_polly.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the resource to list the tags for. You can tag Amazon Polly lexicons and custom voices.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    return out
