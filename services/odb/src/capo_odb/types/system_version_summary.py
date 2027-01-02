"""Generated from Smithy shape ``com.amazonaws.odb#SystemVersionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.string_list


class SystemVersionSummary(TypedDict, closed=True):
    gi_version: NotRequired["str"]
    """<p>The version of GI software.</p>"""
    shape: NotRequired["str"]
    """<p>The Exadata hardware model.</p>"""
    system_versions: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The Exadata system versions that are compatible with the specified Exadata shape and GI version.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SystemVersionSummary:
    out: SystemVersionSummary = {}  # type: ignore[typeddict-item]
    if data.get("giVersion") is not None:
        out["gi_version"] = data["giVersion"]
    if data.get("shape") is not None:
        out["shape"] = data["shape"]
    if data.get("systemVersions") is not None:
        import capo_odb.types.string_list

        out["system_versions"] = capo_odb.types.string_list._deserialize_aws_json_1_0(
            data["systemVersions"]
        )
    return out
