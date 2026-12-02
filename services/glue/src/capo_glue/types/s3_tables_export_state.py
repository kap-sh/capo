"""Generated from Smithy shape ``com.amazonaws.glue#S3TablesExportState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.export_status


class S3TablesExportState(TypedDict, closed=True):
    status: NotRequired["capo_glue.types.export_status.ExportStatus"]
    """<p>The current status of the export. Valid values are <code>ENABLING</code>, <code>ENABLED</code>, <code>DISABLING</code>, <code>DISABLED</code>, and <code>FAILED</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: S3TablesExportState) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_glue.types.export_status

        out["Status"] = capo_glue.types.export_status.serialize_aws_json_1_1(
            value["status"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> S3TablesExportState:
    out: S3TablesExportState = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_glue.types.export_status

        out["status"] = capo_glue.types.export_status.deserialize_aws_json_1_1(
            data["Status"]
        )
    return out
