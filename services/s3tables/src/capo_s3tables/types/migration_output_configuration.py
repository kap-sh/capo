"""Generated from Smithy shape ``com.amazonaws.s3tables#MigrationOutputConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.migration_report_prefixes
    import capo_s3tables.types.s3_bucket_arn


class MigrationOutputConfiguration(TypedDict, closed=True):
    bucket: "capo_s3tables.types.s3_bucket_arn.S3BucketARN"
    """<p>The Amazon Resource Name (ARN) of the general purpose bucket that the migration writes every report to, for example <code>arn:aws:s3:::amzn-s3-demo-bucket</code>. Specify the ARN, not the bucket name.</p>"""
    prefixes: NotRequired[
        "capo_s3tables.types.migration_report_prefixes.MigrationReportPrefixes"
    ]
    """<p>The key prefix for each report.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MigrationOutputConfiguration) -> dict:
    out: dict = {}
    out["bucket"] = value["bucket"]
    if "prefixes" in value:
        import capo_s3tables.types.migration_report_prefixes

        out["prefixes"] = capo_s3tables.types.migration_report_prefixes._serialize_json(
            value["prefixes"]
        )
    return out
