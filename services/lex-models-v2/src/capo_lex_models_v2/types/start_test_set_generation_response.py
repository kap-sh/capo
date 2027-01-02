"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#StartTestSetGenerationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.description
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.role_arn
    import capo_lex_models_v2.types.tag_map
    import capo_lex_models_v2.types.test_set_generation_data_source
    import capo_lex_models_v2.types.test_set_generation_status
    import capo_lex_models_v2.types.test_set_storage_location
    import capo_lex_models_v2.types.timestamp


class StartTestSetGenerationResponse(TypedDict, closed=True):
    test_set_generation_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the test set generation to describe.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p> The creation date and time for the test set generation.</p>"""
    test_set_generation_status: NotRequired[
        "capo_lex_models_v2.types.test_set_generation_status.TestSetGenerationStatus"
    ]
    """<p> The status for the test set generation.</p>"""
    test_set_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The test set name used for the test set generation.</p>"""
    description: NotRequired["capo_lex_models_v2.types.description.Description"]
    """<p>The description used for the test set generation.</p>"""
    storage_location: NotRequired[
        "capo_lex_models_v2.types.test_set_storage_location.TestSetStorageLocation"
    ]
    """<p>The Amazon S3 storage location for the test set generation.</p>"""
    generation_data_source: NotRequired[
        "capo_lex_models_v2.types.test_set_generation_data_source.TestSetGenerationDataSource"
    ]
    """<p> The data source for the test set generation.</p>"""
    role_arn: NotRequired["capo_lex_models_v2.types.role_arn.RoleArn"]
    """<p>The roleARN used for any operation in the test set to access resources in the Amazon Web Services account.</p>"""
    test_set_tags: NotRequired["capo_lex_models_v2.types.tag_map.TagMap"]
    """<p>A list of tags that was used for the test set that is being generated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartTestSetGenerationResponse:
    out: StartTestSetGenerationResponse = {}  # type: ignore[typeddict-item]
    if data.get("testSetGenerationId") is not None:
        out["test_set_generation_id"] = data["testSetGenerationId"]
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    if data.get("testSetGenerationStatus") is not None:
        import capo_lex_models_v2.types.test_set_generation_status

        out["test_set_generation_status"] = (
            capo_lex_models_v2.types.test_set_generation_status._deserialize_json(
                data["testSetGenerationStatus"]
            )
        )
    if data.get("testSetName") is not None:
        out["test_set_name"] = data["testSetName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("storageLocation") is not None:
        import capo_lex_models_v2.types.test_set_storage_location

        out["storage_location"] = (
            capo_lex_models_v2.types.test_set_storage_location._deserialize_json(
                data["storageLocation"]
            )
        )
    if data.get("generationDataSource") is not None:
        import capo_lex_models_v2.types.test_set_generation_data_source

        out["generation_data_source"] = (
            capo_lex_models_v2.types.test_set_generation_data_source._deserialize_json(
                data["generationDataSource"]
            )
        )
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("testSetTags") is not None:
        import capo_lex_models_v2.types.tag_map

        out["test_set_tags"] = capo_lex_models_v2.types.tag_map._deserialize_json(
            data["testSetTags"]
        )
    return out
