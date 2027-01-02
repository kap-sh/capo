"""Generated from Smithy shape ``com.amazonaws.greengrassv2#LambdaLinuxProcessParams``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.lambda_container_params
    import capo_greengrassv2.types.lambda_isolation_mode


class LambdaLinuxProcessParams(TypedDict, closed=True):
    isolation_mode: NotRequired[
        "capo_greengrassv2.types.lambda_isolation_mode.LambdaIsolationMode"
    ]
    """<p>The isolation mode for the process that contains the Lambda function. The process can run in an isolated runtime environment inside the IoT Greengrass container, or as a regular process outside any container.</p> <p>Default: <code>GreengrassContainer</code> </p>"""
    container_params: NotRequired[
        "capo_greengrassv2.types.lambda_container_params.LambdaContainerParams"
    ]
    """<p>The parameters for the container in which the Lambda function runs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LambdaLinuxProcessParams) -> dict:
    out: dict = {}
    if "isolation_mode" in value:
        import capo_greengrassv2.types.lambda_isolation_mode

        out["isolationMode"] = (
            capo_greengrassv2.types.lambda_isolation_mode._serialize_json(
                value["isolation_mode"]
            )
        )
    if "container_params" in value:
        import capo_greengrassv2.types.lambda_container_params

        out["containerParams"] = (
            capo_greengrassv2.types.lambda_container_params._serialize_json(
                value["container_params"]
            )
        )
    return out
