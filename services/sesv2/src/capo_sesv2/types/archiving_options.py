"""Generated from Smithy shape ``com.amazonaws.sesv2#ArchivingOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.archive_arn


class ArchivingOptions(TypedDict, closed=True):
    archive_arn: NotRequired["capo_sesv2.types.archive_arn.ArchiveArn"]
    """<p>The Amazon Resource Name (ARN) of the MailManager archive where the Amazon SES API v2 will archive sent emails.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ArchivingOptions) -> dict:
    out: dict = {}
    if "archive_arn" in value:
        out["ArchiveArn"] = value["archive_arn"]
    return out


def _deserialize_json(data: dict) -> ArchivingOptions:
    out: ArchivingOptions = {}  # type: ignore[typeddict-item]
    if data.get("ArchiveArn") is not None:
        out["archive_arn"] = data["ArchiveArn"]
    return out
