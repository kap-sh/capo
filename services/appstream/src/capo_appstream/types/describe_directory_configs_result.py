"""Generated from Smithy shape ``com.amazonaws.appstream#DescribeDirectoryConfigsResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.directory_config_list
    import capo_appstream.types.string


class DescribeDirectoryConfigsResult(TypedDict, closed=True):
    directory_configs: NotRequired[
        "capo_appstream.types.directory_config_list.DirectoryConfigList"
    ]
    """<p>Information about the directory configurations. Note that although the response syntax in this topic includes the account password, this password is not returned in the actual response. </p>"""
    next_token: NotRequired["capo_appstream.types.string.String"]
    """<p>The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDirectoryConfigsResult:
    out: DescribeDirectoryConfigsResult = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryConfigs") is not None:
        import capo_appstream.types.directory_config_list

        out["directory_configs"] = (
            capo_appstream.types.directory_config_list._deserialize_aws_json_1_1(
                data["DirectoryConfigs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeDirectoryConfigsResult:
    out: DescribeDirectoryConfigsResult = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryConfigs") is not None:
        import capo_appstream.types.directory_config_list

        out["directory_configs"] = (
            capo_appstream.types.directory_config_list._deserialize_cbor(
                data["DirectoryConfigs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: DescribeDirectoryConfigsResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "directory_configs" in value:
        import capo_appstream.types.directory_config_list

        out["directory_configs"] = (
            capo_appstream.types.directory_config_list._redact_sensitive(
                value["directory_configs"]
            )
        )
    return out
