"""Generated from Smithy shape ``com.amazonaws.codedeploy#GetApplicationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.application_info


class GetApplicationOutput(TypedDict, closed=True):
    application: NotRequired["capo_codedeploy.types.application_info.ApplicationInfo"]
    """<p>Information about the application.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetApplicationOutput:
    out: GetApplicationOutput = {}  # type: ignore[typeddict-item]
    if data.get("application") is not None:
        import capo_codedeploy.types.application_info

        out["application"] = (
            capo_codedeploy.types.application_info._deserialize_aws_json_1_1(
                data["application"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetApplicationOutput:
    out: GetApplicationOutput = {}  # type: ignore[typeddict-item]
    if data.get("application") is not None:
        import capo_codedeploy.types.application_info

        out["application"] = capo_codedeploy.types.application_info._deserialize_cbor(
            data["application"]
        )
    return out
