"""Generated from Smithy shape ``com.amazonaws.storagegateway#ListTapesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.marker
    import capo_storage_gateway.types.tape_infos


class ListTapesOutput(TypedDict, closed=True):
    tape_infos: NotRequired["capo_storage_gateway.types.tape_infos.TapeInfos"]
    marker: NotRequired["capo_storage_gateway.types.marker.Marker"]
    """<p>A string that indicates the position at which to begin returning the next list of tapes. Use the marker in your next request to continue pagination of tapes. If there are no more tapes to list, this element does not appear in the response body.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTapesOutput:
    out: ListTapesOutput = {}  # type: ignore[typeddict-item]
    if data.get("TapeInfos") is not None:
        import capo_storage_gateway.types.tape_infos

        out["tape_infos"] = (
            capo_storage_gateway.types.tape_infos._deserialize_aws_json_1_1(
                data["TapeInfos"]
            )
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
