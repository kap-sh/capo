"""Generated from Smithy shape ``com.amazonaws.wafv2#CaptchaAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.custom_request_handling


class CaptchaAction(TypedDict, closed=True):
    custom_request_handling: NotRequired[
        "capo_wafv2.types.custom_request_handling.CustomRequestHandling"
    ]
    """<p>Defines custom handling for the web request, used when the <code>CAPTCHA</code> inspection determines that the request's token is valid and unexpired.</p> <p>For information about customizing web requests and responses, see <a href="https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html">Customizing web requests and responses in WAF</a> in the <i>WAF Developer Guide</i>. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CaptchaAction) -> dict:
    out: dict = {}
    if "custom_request_handling" in value:
        import capo_wafv2.types.custom_request_handling

        out["CustomRequestHandling"] = (
            capo_wafv2.types.custom_request_handling._serialize_aws_json_1_1(
                value["custom_request_handling"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> CaptchaAction:
    out: CaptchaAction = {}  # type: ignore[typeddict-item]
    if data.get("CustomRequestHandling") is not None:
        import capo_wafv2.types.custom_request_handling

        out["custom_request_handling"] = (
            capo_wafv2.types.custom_request_handling._deserialize_aws_json_1_1(
                data["CustomRequestHandling"]
            )
        )
    return out
