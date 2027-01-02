"""Generated from Smithy shape ``com.amazonaws.ecs#ExpressGatewayServiceStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.express_gateway_service_status_code
    import capo_ecs.types.string


class ExpressGatewayServiceStatus(TypedDict, closed=True):
    status_code: NotRequired[
        "capo_ecs.types.express_gateway_service_status_code.ExpressGatewayServiceStatusCode"
    ]
    """<p>The status of the Express service.</p>"""
    status_reason: NotRequired["capo_ecs.types.string.String"]
    """<p>Information about why the Express service is in the current status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExpressGatewayServiceStatus:
    out: ExpressGatewayServiceStatus = {}  # type: ignore[typeddict-item]
    if data.get("statusCode") is not None:
        import capo_ecs.types.express_gateway_service_status_code

        out["status_code"] = (
            capo_ecs.types.express_gateway_service_status_code._deserialize_aws_json_1_1(
                data["statusCode"]
            )
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    return out
