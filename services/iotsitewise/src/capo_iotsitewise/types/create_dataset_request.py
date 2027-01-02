"""Generated from Smithy shape ``com.amazonaws.iotsitewise#CreateDatasetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.client_token
    import capo_iotsitewise.types.dataset_config
    import capo_iotsitewise.types.dataset_source
    import capo_iotsitewise.types.dataset_type_enum
    import capo_iotsitewise.types.description
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.metadata
    import capo_iotsitewise.types.restricted_name
    import capo_iotsitewise.types.tag_map
    import capo_iotsitewise.types.workspace_name


class CreateDatasetRequest(TypedDict, closed=True):
    dataset_id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the dataset.</p>"""
    dataset_name: "capo_iotsitewise.types.restricted_name.RestrictedName"
    """<p>The name of the dataset.</p>"""
    dataset_description: NotRequired["capo_iotsitewise.types.description.Description"]
    """<p>A description about the dataset, and its functionality.</p>"""
    dataset_type: NotRequired[
        "capo_iotsitewise.types.dataset_type_enum.DatasetTypeEnum"
    ]
    """<p>The type of dataset: a session dataset, a curated dataset, or a connection to an external datasource.</p>"""
    dataset_config: NotRequired["capo_iotsitewise.types.dataset_config.DatasetConfig"]
    """<p>The configuration for the dataset.</p>"""
    workspace_name: NotRequired["capo_iotsitewise.types.workspace_name.WorkspaceName"]
    """<p>The name of the workspace that contains the dataset. Required for session and curated datasets. Omit this field for datasets that connect to an external datasource.</p>"""
    metadata: NotRequired["capo_iotsitewise.types.metadata.Metadata"]
    """<p>The metadata for the dataset, provided as key-value pairs.</p>"""
    dataset_source: "capo_iotsitewise.types.dataset_source.DatasetSource"
    """<p>The data source for the dataset.</p>"""
    client_token: NotRequired["capo_iotsitewise.types.client_token.ClientToken"]
    """<p>A unique case-sensitive identifier that you can provide to ensure the idempotency of the request. Don't reuse this client token if a new idempotent request is required.</p>"""
    tags: NotRequired["capo_iotsitewise.types.tag_map.TagMap"]
    """<p>A list of key-value pairs that contain metadata for the access policy. For more information, see <a href="https://docs.aws.amazon.com/iot-sitewise/latest/userguide/tag-resources.html">Tagging your IoT SiteWise resources</a> in the <i>IoT SiteWise User Guide</i>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDatasetRequest) -> dict:
    out: dict = {}
    if "dataset_id" in value:
        out["datasetId"] = value["dataset_id"]
    out["datasetName"] = value["dataset_name"]
    if "dataset_description" in value:
        out["datasetDescription"] = value["dataset_description"]
    if "dataset_type" in value:
        import capo_iotsitewise.types.dataset_type_enum

        out["datasetType"] = capo_iotsitewise.types.dataset_type_enum._serialize_json(
            value["dataset_type"]
        )
    if "dataset_config" in value:
        import capo_iotsitewise.types.dataset_config

        out["datasetConfig"] = capo_iotsitewise.types.dataset_config._serialize_json(
            value["dataset_config"]
        )
    if "workspace_name" in value:
        out["workspaceName"] = value["workspace_name"]
    if "metadata" in value:
        import capo_iotsitewise.types.metadata

        out["metadata"] = capo_iotsitewise.types.metadata._serialize_json(
            value["metadata"]
        )
    import capo_iotsitewise.types.dataset_source

    out["datasetSource"] = capo_iotsitewise.types.dataset_source._serialize_json(
        value["dataset_source"]
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_iotsitewise.types.tag_map

        out["tags"] = capo_iotsitewise.types.tag_map._serialize_json(value["tags"])
    return out
