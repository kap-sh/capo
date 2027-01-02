"""Generated from Smithy shape ``com.amazonaws.devopsagent#AssetContent``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_devops_agent.errors import SerializationError
from capo_devops_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_devops_agent.types.asset_file_content
    import capo_devops_agent.types.asset_source_url_content
    import capo_devops_agent.types.asset_zip_content


class AssetContentFileMember(TypedDict, closed=True):
    file: "capo_devops_agent.types.asset_file_content.AssetFileContent"


class AssetContentZipMember(TypedDict, closed=True):
    zip: "capo_devops_agent.types.asset_zip_content.AssetZipContent"


class AssetContentSourceUrlMember(TypedDict, closed=True):
    sourceUrl: "capo_devops_agent.types.asset_source_url_content.AssetSourceUrlContent"


AssetContent: TypeAlias = (
    AssetContentFileMember
    | AssetContentZipMember
    | AssetContentSourceUrlMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AssetContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AssetContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "file" in value:
        import capo_devops_agent.types.asset_file_content

        return {
            "file": capo_devops_agent.types.asset_file_content._serialize_json(
                value["file"]
            )
        }
    elif "zip" in value:
        import capo_devops_agent.types.asset_zip_content

        return {
            "zip": capo_devops_agent.types.asset_zip_content._serialize_json(
                value["zip"]
            )
        }
    elif "sourceUrl" in value:
        import capo_devops_agent.types.asset_source_url_content

        return {
            "sourceUrl": capo_devops_agent.types.asset_source_url_content._serialize_json(
                value["sourceUrl"]
            )
        }
    else:
        raise SerializationError("AssetContent: no variant present")
