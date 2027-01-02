"""Generated from Smithy shape ``com.amazonaws.pcs#JobSubmitPluginType``."""

from typing import Literal, TypeAlias, cast

"""<p>The runtime language used to execute the custom script. Valid values:</p> <ul> <li> <p> <code>STARLARK</code> – The script uses Starlark syntax.</p> </li> </ul>"""
JobSubmitPluginType: TypeAlias = Literal["STARLARK",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: JobSubmitPluginType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> JobSubmitPluginType:
    return cast(JobSubmitPluginType, data)
