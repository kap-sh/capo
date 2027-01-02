"""Generated from Smithy shape ``com.amazonaws.connect#DescribeAttachedFilesConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connect.types.attached_files_configuration


class DescribeAttachedFilesConfigurationResponse(TypedDict, closed=True):
    attached_files_configuration: (
        "capo_connect.types.attached_files_configuration.AttachedFilesConfiguration"
    )
    """<p>Information about the attached files configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAttachedFilesConfigurationResponse:
    out: DescribeAttachedFilesConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("AttachedFilesConfiguration") is not None:
        import capo_connect.types.attached_files_configuration

        out["attached_files_configuration"] = (
            capo_connect.types.attached_files_configuration._deserialize_json(
                data["AttachedFilesConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeAttachedFilesConfigurationResponse.attached_files_configuration required"
        )
    return out
