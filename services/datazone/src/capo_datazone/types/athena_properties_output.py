"""Generated from Smithy shape ``com.amazonaws.datazone#AthenaPropertiesOutput``."""

from typing_extensions import NotRequired, TypedDict


class AthenaPropertiesOutput(TypedDict, closed=True):
    workgroup_name: NotRequired["str"]
    """<p>The Amazon Athena workgroup name of a connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AthenaPropertiesOutput:
    out: AthenaPropertiesOutput = {}  # type: ignore[typeddict-item]
    if data.get("workgroupName") is not None:
        out["workgroup_name"] = data["workgroupName"]
    return out
