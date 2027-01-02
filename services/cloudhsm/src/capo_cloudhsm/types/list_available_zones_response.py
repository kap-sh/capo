"""Generated from Smithy shape ``com.amazonaws.cloudhsm#ListAvailableZonesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm.types.az_list


class ListAvailableZonesResponse(TypedDict, closed=True):
    az_list: NotRequired["capo_cloudhsm.types.az_list.AZList"]
    """<p>The list of Availability Zones that have available AWS CloudHSM capacity.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAvailableZonesResponse:
    out: ListAvailableZonesResponse = {}  # type: ignore[typeddict-item]
    if data.get("AZList") is not None:
        import capo_cloudhsm.types.az_list

        out["az_list"] = capo_cloudhsm.types.az_list._deserialize_aws_json_1_1(
            data["AZList"]
        )
    return out
