"""Generated from Smithy shape ``com.amazonaws.clouddirectory#UpgradePublishedSchemaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn


class UpgradePublishedSchemaResponse(TypedDict, closed=True):
    upgraded_schema_arn: NotRequired["capo_clouddirectory.types.arn.Arn"]
    """<p>The ARN of the upgraded schema that is returned as part of the response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpgradePublishedSchemaResponse:
    out: UpgradePublishedSchemaResponse = {}  # type: ignore[typeddict-item]
    if data.get("UpgradedSchemaArn") is not None:
        out["upgraded_schema_arn"] = data["UpgradedSchemaArn"]
    return out
