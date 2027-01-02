"""Generated from Smithy shape ``com.amazonaws.storagegateway#DescribeTapesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.marker
    import capo_storage_gateway.types.tapes


class DescribeTapesOutput(TypedDict, closed=True):
    tapes: NotRequired["capo_storage_gateway.types.tapes.Tapes"]
    """<p>An array of virtual tape descriptions.</p>"""
    marker: NotRequired["capo_storage_gateway.types.marker.Marker"]
    """<p>An opaque string that can be used as part of a subsequent <code>DescribeTapes</code> call to retrieve the next page of results.</p> <p>If a response does not contain a marker, then there are no more results to be retrieved.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeTapesOutput:
    out: DescribeTapesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Tapes") is not None:
        import capo_storage_gateway.types.tapes

        out["tapes"] = capo_storage_gateway.types.tapes._deserialize_aws_json_1_1(
            data["Tapes"]
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
