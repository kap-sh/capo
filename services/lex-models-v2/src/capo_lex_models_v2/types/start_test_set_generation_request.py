"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#StartTestSetGenerationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.description
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.role_arn
    import capo_lex_models_v2.types.tag_map
    import capo_lex_models_v2.types.test_set_generation_data_source
    import capo_lex_models_v2.types.test_set_storage_location


class StartTestSetGenerationRequest(TypedDict, closed=True):
    test_set_name: "capo_lex_models_v2.types.name.Name"
    """<p>The test set name for the test set generation request.</p>"""
    description: NotRequired["capo_lex_models_v2.types.description.Description"]
    """<p>The test set description for the test set generation request.</p>"""
    storage_location: (
        "capo_lex_models_v2.types.test_set_storage_location.TestSetStorageLocation"
    )
    """<p>The Amazon S3 storage location for the test set generation.</p>"""
    generation_data_source: "capo_lex_models_v2.types.test_set_generation_data_source.TestSetGenerationDataSource"
    """<p>The data source for the test set generation.</p>"""
    role_arn: "capo_lex_models_v2.types.role_arn.RoleArn"
    """<p>The roleARN used for any operation in the test set to access resources in the Amazon Web Services account.</p>"""
    test_set_tags: NotRequired["capo_lex_models_v2.types.tag_map.TagMap"]
    """<p>A list of tags to add to the test set. You can only add tags when you import/generate a new test set. You can't use the <code>UpdateTestSet</code> operation to update tags. To update tags, use the <code>TagResource</code> operation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartTestSetGenerationRequest) -> dict:
    out: dict = {}
    out["testSetName"] = value["test_set_name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_lex_models_v2.types.test_set_storage_location

    out["storageLocation"] = (
        capo_lex_models_v2.types.test_set_storage_location._serialize_json(
            value["storage_location"]
        )
    )
    import capo_lex_models_v2.types.test_set_generation_data_source

    out["generationDataSource"] = (
        capo_lex_models_v2.types.test_set_generation_data_source._serialize_json(
            value["generation_data_source"]
        )
    )
    out["roleArn"] = value["role_arn"]
    if "test_set_tags" in value:
        import capo_lex_models_v2.types.tag_map

        out["testSetTags"] = capo_lex_models_v2.types.tag_map._serialize_json(
            value["test_set_tags"]
        )
    return out
