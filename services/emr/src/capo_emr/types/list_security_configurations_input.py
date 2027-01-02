"""Generated from Smithy shape ``com.amazonaws.emr#ListSecurityConfigurationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.marker


class ListSecurityConfigurationsInput(TypedDict, closed=True):
    marker: NotRequired["capo_emr.types.marker.Marker"]
    """<p>The pagination token that indicates the set of results to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListSecurityConfigurationsInput) -> dict:
    out: dict = {}
    if "marker" in value:
        out["Marker"] = value["marker"]
    return out
