"""Generated from Smithy shape ``com.amazonaws.applicationcostprofiler#ImportApplicationUsageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_applicationcostprofiler.types.source_s3_location


class ImportApplicationUsageRequest(TypedDict, closed=True):
    source_s3_location: (
        "capo_applicationcostprofiler.types.source_s3_location.SourceS3Location"
    )
    """<p>Amazon S3 location to import application usage data from.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ImportApplicationUsageRequest) -> dict:
    out: dict = {}
    import capo_applicationcostprofiler.types.source_s3_location

    out["sourceS3Location"] = (
        capo_applicationcostprofiler.types.source_s3_location._serialize_json(
            value["source_s3_location"]
        )
    )
    return out
