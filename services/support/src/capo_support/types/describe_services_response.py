"""Generated from Smithy shape ``com.amazonaws.support#DescribeServicesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.service_list


class DescribeServicesResponse(TypedDict, closed=True):
    services: NotRequired["capo_support.types.service_list.ServiceList"]
    """<p>A JSON-formatted list of Amazon Web Services services.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeServicesResponse:
    out: DescribeServicesResponse = {}  # type: ignore[typeddict-item]
    if data.get("services") is not None:
        import capo_support.types.service_list

        out["services"] = capo_support.types.service_list._deserialize_aws_json_1_1(
            data["services"]
        )
    return out
