"""Generated from Smithy shape ``com.amazonaws.sesv2#CreateExportJobRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.export_data_source
    import capo_sesv2.types.export_destination


class CreateExportJobRequest(TypedDict, closed=True):
    export_data_source: "capo_sesv2.types.export_data_source.ExportDataSource"
    """<p>The data source for the export job.</p>"""
    export_destination: "capo_sesv2.types.export_destination.ExportDestination"
    """<p>The destination for the export job. Specify only <code>DataFormat</code>. Do not include <code>S3Url</code> in this request. SES writes the export file to a location that it manages and returns the download URL in <code>GetExportJob</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateExportJobRequest) -> dict:
    out: dict = {}
    import capo_sesv2.types.export_data_source

    out["ExportDataSource"] = capo_sesv2.types.export_data_source._serialize_json(
        value["export_data_source"]
    )
    import capo_sesv2.types.export_destination

    out["ExportDestination"] = capo_sesv2.types.export_destination._serialize_json(
        value["export_destination"]
    )
    return out


def _redact_sensitive(value: CreateExportJobRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "export_data_source" in value:
        import capo_sesv2.types.export_data_source

        out["export_data_source"] = (
            capo_sesv2.types.export_data_source._redact_sensitive(
                value["export_data_source"]
            )
        )
    return out
