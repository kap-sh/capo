"""Generated from Smithy shape ``com.amazonaws.clouddirectory#UpgradeAppliedSchemaRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn
    import capo_clouddirectory.types.bool


class UpgradeAppliedSchemaRequest(TypedDict, closed=True):
    published_schema_arn: "capo_clouddirectory.types.arn.Arn"
    """<p>The revision of the published schema to upgrade the directory to.</p>"""
    directory_arn: "capo_clouddirectory.types.arn.Arn"
    """<p>The ARN for the directory to which the upgraded schema will be applied.</p>"""
    dry_run: NotRequired["capo_clouddirectory.types.bool.Bool"]
    """<p>Used for testing whether the major version schemas are backward compatible or not. If schema compatibility fails, an exception would be thrown else the call would succeed but no changes will be saved. This parameter is optional.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpgradeAppliedSchemaRequest) -> dict:
    out: dict = {}
    out["PublishedSchemaArn"] = value["published_schema_arn"]
    out["DirectoryArn"] = value["directory_arn"]
    if "dry_run" in value:
        out["DryRun"] = value["dry_run"]
    return out
