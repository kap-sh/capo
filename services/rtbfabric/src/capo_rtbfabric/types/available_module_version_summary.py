"""Generated from Smithy shape ``com.amazonaws.rtbfabric#AvailableModuleVersionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_rtbfabric.types.module_version_arn
    import capo_rtbfabric.types.module_version_status
    import capo_rtbfabric.types.semantic_version


class AvailableModuleVersionSummary(TypedDict, closed=True):
    version: "capo_rtbfabric.types.semantic_version.SemanticVersion"
    """<p>The version.</p>"""
    module_version_arn: "capo_rtbfabric.types.module_version_arn.ModuleVersionArn"
    """<p>The version's ARN.</p>"""
    status: "capo_rtbfabric.types.module_version_status.ModuleVersionStatus"
    """<p>ACTIVE or DEPRECATED.</p>"""
    created_at: "datetime.datetime"
    """<p>The time when the version was created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AvailableModuleVersionSummary) -> dict:
    out: dict = {}
    out["version"] = value["version"]
    out["moduleVersionArn"] = value["module_version_arn"]
    import capo_rtbfabric.types.module_version_status

    out["status"] = capo_rtbfabric.types.module_version_status.serialize_json(
        value["status"]
    )
    import capo_rtbfabric.types._prelude.timestamp

    out["createdAt"] = capo_rtbfabric.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    return out


def deserialize_json(data: dict) -> AvailableModuleVersionSummary:
    out: AvailableModuleVersionSummary = {}  # type: ignore[typeddict-item]
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = ""
    if data.get("moduleVersionArn") is not None:
        out["module_version_arn"] = data["moduleVersionArn"]
    else:
        out["module_version_arn"] = ""
    if data.get("status") is not None:
        import capo_rtbfabric.types.module_version_status

        out["status"] = capo_rtbfabric.types.module_version_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_rtbfabric.types.module_version_status.ModuleVersionStatus", ""
        )
    if data.get("createdAt") is not None:
        import capo_rtbfabric.types._prelude.timestamp

        out["created_at"] = capo_rtbfabric.types._prelude.timestamp.deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
