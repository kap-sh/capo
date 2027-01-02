"""Generated from Smithy shape ``com.amazonaws.apprunner#DescribeServiceResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_apprunner.errors import DeserializationError

if TYPE_CHECKING:
    import capo_apprunner.types.service


class DescribeServiceResponse(TypedDict, closed=True):
    service: "capo_apprunner.types.service.Service"
    """<p>A full description of the App Runner service that you specified in this request.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeServiceResponse:
    out: DescribeServiceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Service") is not None:
        import capo_apprunner.types.service

        out["service"] = capo_apprunner.types.service._deserialize_aws_json_1_0(
            data["Service"]
        )
    else:
        raise DeserializationError("DescribeServiceResponse.service required")
    return out


def _redact_sensitive(value: DescribeServiceResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "service" in value:
        import capo_apprunner.types.service

        out["service"] = capo_apprunner.types.service._redact_sensitive(
            value["service"]
        )
    return out
