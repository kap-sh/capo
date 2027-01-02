"""Generated from Smithy shape ``com.amazonaws.clouddirectory#PublishSchemaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn


class PublishSchemaResponse(TypedDict, closed=True):
    published_schema_arn: NotRequired["capo_clouddirectory.types.arn.Arn"]
    """<p>The ARN that is associated with the published schema. For more information, see <a>arns</a>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PublishSchemaResponse:
    out: PublishSchemaResponse = {}  # type: ignore[typeddict-item]
    if data.get("PublishedSchemaArn") is not None:
        out["published_schema_arn"] = data["PublishedSchemaArn"]
    return out
