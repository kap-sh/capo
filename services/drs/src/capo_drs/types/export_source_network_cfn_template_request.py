"""Generated from Smithy shape ``com.amazonaws.drs#ExportSourceNetworkCfnTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_drs.types.source_network_id


class ExportSourceNetworkCfnTemplateRequest(TypedDict, closed=True):
    source_network_id: "capo_drs.types.source_network_id.SourceNetworkID"
    """<p>The Source Network ID to export its CloudFormation template to an S3 bucket.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExportSourceNetworkCfnTemplateRequest) -> dict:
    out: dict = {}
    out["sourceNetworkID"] = value["source_network_id"]
    return out
