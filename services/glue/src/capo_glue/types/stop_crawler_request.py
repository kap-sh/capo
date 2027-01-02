"""Generated from Smithy shape ``com.amazonaws.glue#StopCrawlerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string


class StopCrawlerRequest(TypedDict, closed=True):
    name: "capo_glue.types.name_string.NameString"
    """<p>Name of the crawler to stop.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopCrawlerRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out
