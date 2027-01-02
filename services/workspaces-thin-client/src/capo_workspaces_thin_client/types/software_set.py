"""Generated from Smithy shape ``com.amazonaws.workspacesthinclient#SoftwareSet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_thin_client.types.arn
    import capo_workspaces_thin_client.types.software_list
    import capo_workspaces_thin_client.types.software_set_id
    import capo_workspaces_thin_client.types.software_set_validation_status
    import capo_workspaces_thin_client.types.timestamp


class SoftwareSet(TypedDict, closed=True):
    id: NotRequired["capo_workspaces_thin_client.types.software_set_id.SoftwareSetId"]
    """<p>The ID of the software set.</p>"""
    version: NotRequired["str"]
    """<p>The version of the software set.</p>"""
    released_at: NotRequired["capo_workspaces_thin_client.types.timestamp.Timestamp"]
    """<p>The timestamp of when the software set was released.</p>"""
    supported_until: NotRequired[
        "capo_workspaces_thin_client.types.timestamp.Timestamp"
    ]
    """<p>The timestamp of the end of support for the software set.</p>"""
    validation_status: NotRequired[
        "capo_workspaces_thin_client.types.software_set_validation_status.SoftwareSetValidationStatus"
    ]
    """<p>An option to define if the software set has been validated.</p>"""
    software: NotRequired[
        "capo_workspaces_thin_client.types.software_list.SoftwareList"
    ]
    """<p>A list of the software components in the software set.</p>"""
    arn: NotRequired["capo_workspaces_thin_client.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the software set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SoftwareSet:
    out: SoftwareSet = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("releasedAt") is not None:
        import capo_workspaces_thin_client.types.timestamp

        out["released_at"] = (
            capo_workspaces_thin_client.types.timestamp._deserialize_json(
                data["releasedAt"]
            )
        )
    if data.get("supportedUntil") is not None:
        import capo_workspaces_thin_client.types.timestamp

        out["supported_until"] = (
            capo_workspaces_thin_client.types.timestamp._deserialize_json(
                data["supportedUntil"]
            )
        )
    if data.get("validationStatus") is not None:
        import capo_workspaces_thin_client.types.software_set_validation_status

        out["validation_status"] = (
            capo_workspaces_thin_client.types.software_set_validation_status._deserialize_json(
                data["validationStatus"]
            )
        )
    if data.get("software") is not None:
        import capo_workspaces_thin_client.types.software_list

        out["software"] = (
            capo_workspaces_thin_client.types.software_list._deserialize_json(
                data["software"]
            )
        )
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
