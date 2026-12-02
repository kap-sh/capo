"""Generated from Smithy shape ``com.amazonaws.glue#CatalogDiscoveryError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_discovery_error_code
    import capo_glue.types.catalog_discovery_error_message


class CatalogDiscoveryError(TypedDict, closed=True):
    error_code: NotRequired[
        "capo_glue.types.catalog_discovery_error_code.CatalogDiscoveryErrorCode"
    ]
    """<p>The code that identifies the problem.</p>"""
    error_message: NotRequired[
        "capo_glue.types.catalog_discovery_error_message.CatalogDiscoveryErrorMessage"
    ]
    """<p>A description of the problem.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CatalogDiscoveryError) -> dict:
    out: dict = {}
    if "error_code" in value:
        out["ErrorCode"] = value["error_code"]
    if "error_message" in value:
        out["ErrorMessage"] = value["error_message"]
    return out


def deserialize_aws_json_1_1(data: dict) -> CatalogDiscoveryError:
    out: CatalogDiscoveryError = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
