"""Generated from Smithy shape ``com.amazonaws.mailmanager#StartArchiveExportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_mailmanager.types.archive_filters
    import capo_mailmanager.types.archive_id
    import capo_mailmanager.types.export_destination_configuration
    import capo_mailmanager.types.export_max_results


class StartArchiveExportRequest(TypedDict, closed=True):
    archive_id: "capo_mailmanager.types.archive_id.ArchiveId"
    """<p>The identifier of the archive to export emails from.</p>"""
    filters: NotRequired["capo_mailmanager.types.archive_filters.ArchiveFilters"]
    """<p>Criteria to filter which emails are included in the export.</p>"""
    from_timestamp: "datetime.datetime"
    """<p>The start of the timestamp range to include emails from.</p>"""
    to_timestamp: "datetime.datetime"
    """<p>The end of the timestamp range to include emails from.</p>"""
    max_results: NotRequired[
        "capo_mailmanager.types.export_max_results.ExportMaxResults"
    ]
    """<p>The maximum number of email items to include in the export.</p>"""
    export_destination_configuration: "capo_mailmanager.types.export_destination_configuration.ExportDestinationConfiguration"
    """<p>Details on where to deliver the exported email data.</p>"""
    include_metadata: NotRequired["bool"]
    """<p>Whether to include message metadata as JSON files in the export.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StartArchiveExportRequest) -> dict:
    out: dict = {}
    out["ArchiveId"] = value["archive_id"]
    if "filters" in value:
        import capo_mailmanager.types.archive_filters

        out["Filters"] = capo_mailmanager.types.archive_filters._serialize_aws_json_1_0(
            value["filters"]
        )
    import capo_mailmanager.types._prelude.timestamp

    out["FromTimestamp"] = (
        capo_mailmanager.types._prelude.timestamp._serialize_aws_json_1_0(
            value["from_timestamp"]
        )
    )
    import capo_mailmanager.types._prelude.timestamp

    out["ToTimestamp"] = (
        capo_mailmanager.types._prelude.timestamp._serialize_aws_json_1_0(
            value["to_timestamp"]
        )
    )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    import capo_mailmanager.types.export_destination_configuration

    out["ExportDestinationConfiguration"] = (
        capo_mailmanager.types.export_destination_configuration._serialize_aws_json_1_0(
            value["export_destination_configuration"]
        )
    )
    if "include_metadata" in value:
        out["IncludeMetadata"] = value["include_metadata"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StartArchiveExportRequest) -> dict:
    out: dict = {}
    out["ArchiveId"] = value["archive_id"]
    if "filters" in value:
        import capo_mailmanager.types.archive_filters

        out["Filters"] = capo_mailmanager.types.archive_filters._serialize_cbor(
            value["filters"]
        )
    import capo_mailmanager.types._prelude.timestamp

    out["FromTimestamp"] = capo_mailmanager.types._prelude.timestamp._serialize_cbor(
        value["from_timestamp"]
    )
    import capo_mailmanager.types._prelude.timestamp

    out["ToTimestamp"] = capo_mailmanager.types._prelude.timestamp._serialize_cbor(
        value["to_timestamp"]
    )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    import capo_mailmanager.types.export_destination_configuration

    out["ExportDestinationConfiguration"] = (
        capo_mailmanager.types.export_destination_configuration._serialize_cbor(
            value["export_destination_configuration"]
        )
    )
    if "include_metadata" in value:
        out["IncludeMetadata"] = value["include_metadata"]
    return out
