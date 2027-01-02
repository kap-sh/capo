"""Generated from Smithy shape ``com.amazonaws.ssmsap#GetApplicationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.application
    import capo_ssm_sap.types.tag_map


class GetApplicationOutput(TypedDict, closed=True):
    application: NotRequired["capo_ssm_sap.types.application.Application"]
    """<p>Returns all of the metadata of an application registered with AWS Systems Manager for SAP.</p>"""
    tags: NotRequired["capo_ssm_sap.types.tag_map.TagMap"]
    """<p>The tags of a registered application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetApplicationOutput:
    out: GetApplicationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Application") is not None:
        import capo_ssm_sap.types.application

        out["application"] = capo_ssm_sap.types.application._deserialize_json(
            data["Application"]
        )
    if data.get("Tags") is not None:
        import capo_ssm_sap.types.tag_map

        out["tags"] = capo_ssm_sap.types.tag_map._deserialize_json(data["Tags"])
    return out
