"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsWafv2ActionAllowDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_wafv2_custom_request_handling_details


class AwsWafv2ActionAllowDetails(TypedDict, closed=True):
    custom_request_handling: NotRequired[
        "capo_securityhub.types.aws_wafv2_custom_request_handling_details.AwsWafv2CustomRequestHandlingDetails"
    ]
    """<p> Defines custom handling for the web request. For information about customizing web requests and responses, see <a href="https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html">Customizing web requests and responses in WAF</a> in the <i>WAF Developer Guide.</i>. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsWafv2ActionAllowDetails) -> dict:
    out: dict = {}
    if "custom_request_handling" in value:
        import capo_securityhub.types.aws_wafv2_custom_request_handling_details

        out["CustomRequestHandling"] = (
            capo_securityhub.types.aws_wafv2_custom_request_handling_details._serialize_json(
                value["custom_request_handling"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsWafv2ActionAllowDetails:
    out: AwsWafv2ActionAllowDetails = {}  # type: ignore[typeddict-item]
    if data.get("CustomRequestHandling") is not None:
        import capo_securityhub.types.aws_wafv2_custom_request_handling_details

        out["custom_request_handling"] = (
            capo_securityhub.types.aws_wafv2_custom_request_handling_details._deserialize_json(
                data["CustomRequestHandling"]
            )
        )
    return out
