"""Generated from Smithy shape ``com.amazonaws.datazone#AthenaPropertiesInput``."""

from typing_extensions import NotRequired, TypedDict


class AthenaPropertiesInput(TypedDict, closed=True):
    workgroup_name: NotRequired["str"]
    """<p>The Amazon Athena workgroup name of a connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AthenaPropertiesInput) -> dict:
    out: dict = {}
    if "workgroup_name" in value:
        out["workgroupName"] = value["workgroup_name"]
    return out
