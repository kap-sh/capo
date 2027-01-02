"""Generated from Smithy shape ``com.amazonaws.drs#ExportSourceNetworkCfnTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.large_bounded_string


class ExportSourceNetworkCfnTemplateResponse(TypedDict, closed=True):
    s3_destination_url: NotRequired[
        "capo_drs.types.large_bounded_string.LargeBoundedString"
    ]
    """<p>S3 bucket URL where the Source Network CloudFormation template was exported to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExportSourceNetworkCfnTemplateResponse:
    out: ExportSourceNetworkCfnTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("s3DestinationUrl") is not None:
        out["s3_destination_url"] = data["s3DestinationUrl"]
    return out
