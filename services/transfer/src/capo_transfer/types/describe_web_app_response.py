"""Generated from Smithy shape ``com.amazonaws.transfer#DescribeWebAppResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_transfer.errors import DeserializationError

if TYPE_CHECKING:
    import capo_transfer.types.described_web_app


class DescribeWebAppResponse(TypedDict, closed=True):
    web_app: "capo_transfer.types.described_web_app.DescribedWebApp"
    """<p>Returns a structure that contains the details of the web app.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeWebAppResponse:
    out: DescribeWebAppResponse = {}  # type: ignore[typeddict-item]
    if data.get("WebApp") is not None:
        import capo_transfer.types.described_web_app

        out["web_app"] = (
            capo_transfer.types.described_web_app._deserialize_aws_json_1_1(
                data["WebApp"]
            )
        )
    else:
        raise DeserializationError("DescribeWebAppResponse.web_app required")
    return out
