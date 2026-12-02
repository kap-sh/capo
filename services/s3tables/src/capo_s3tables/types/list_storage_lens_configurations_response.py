"""Generated from Smithy shape ``com.amazonaws.s3tables#ListStorageLensConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.next_token
    import capo_s3tables.types.storage_lens_configuration_summary_list


class ListStorageLensConfigurationsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_s3tables.types.next_token.NextToken"]
    """<p>A token to pass as <code>nextToken</code> to get the next page of results. If there are no more results, this value isn't returned.</p>"""
    storage_lens_configurations: "capo_s3tables.types.storage_lens_configuration_summary_list.StorageLensConfigurationSummaryList"
    """<p>The S3 Storage Lens configurations.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListStorageLensConfigurationsResponse) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    import capo_s3tables.types.storage_lens_configuration_summary_list

    out["storageLensConfigurations"] = (
        capo_s3tables.types.storage_lens_configuration_summary_list.serialize_json(
            value["storage_lens_configurations"]
        )
    )
    return out


def deserialize_json(data: dict) -> ListStorageLensConfigurationsResponse:
    out: ListStorageLensConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("storageLensConfigurations") is not None:
        import capo_s3tables.types.storage_lens_configuration_summary_list

        out["storage_lens_configurations"] = (
            capo_s3tables.types.storage_lens_configuration_summary_list.deserialize_json(
                data["storageLensConfigurations"]
            )
        )
    else:
        out["storage_lens_configurations"] = []
    return out
